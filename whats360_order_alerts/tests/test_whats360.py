import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from odoo.tests import TransactionCase, tagged

CAPTURED = []


class _MockHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        CAPTURED.append({'path': parsed.path, 'query': parse_qs(parsed.query)})
        body = json.dumps({'success': True, 'message': 'ok', 'response': {}}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


@tagged('post_install', '-at_install')
class TestWhats360OrderAlerts(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), _MockHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.params = cls.env['ir.config_parameter'].sudo()
        cls.partner = cls.env['res.partner'].create({
            'name': 'Nile Trading',
            'phone': '+20 103 074 1766',
        })

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        super().tearDownClass()

    def setUp(self):
        super().setUp()
        CAPTURED.clear()
        self.params.set_param('whats360.enabled', 'True')
        self.params.set_param('whats360.instance_id', 'whats360user')
        self.params.set_param('whats360.token', 'test-token-123')
        self.params.set_param('whats360.api_url', 'http://127.0.0.1:%s/api/v1' % self.port)

    def _create_lead(self, partner=None, **vals):
        values = {
            'name': 'Order 4711 - 2 cartons',
            'partner_id': (partner or self.partner).id,
        }
        values.update(vals)
        return self.env['crm.lead'].create(values)

    def test_phone_normalization(self):
        api = self.env['whats360.api']
        cases = {
            '+20 103 074 1766': '201030741766',
            '00201030741766': '201030741766',
            '00 20-103-074-1766': '201030741766',
            '(201) 030-741-766': '201030741766',
            '': '',
            '12345': '',
        }
        for source, expected in cases.items():
            self.assertEqual(api._normalize_phone(source), expected, 'phone %r' % source)

    def test_request_shape(self):
        api = self.env['whats360.api']
        config = api._get_config()
        request = api._build_request(config, '+20 103 074 1766', 'Hello')
        self.assertEqual(request['method'], 'GET')
        self.assertEqual(request['url'], 'http://127.0.0.1:%s/api/v1/send-text' % self.port)
        self.assertEqual(request['params'], {
            'token': 'test-token-123',
            'instance_id': 'whats360user',
            'jid': '201030741766@s.whatsapp.net',
            'msg': 'Hello',
        })

    def test_lead_creation_sends_the_message(self):
        lead = self._create_lead()
        self.assertEqual(len(CAPTURED), 1, 'the API must be called once')
        call = CAPTURED[0]
        self.assertEqual(call['path'], '/api/v1/send-text')
        self.assertEqual(call['query']['token'], ['test-token-123'])
        self.assertEqual(call['query']['instance_id'], ['whats360user'])
        self.assertEqual(call['query']['jid'], ['201030741766@s.whatsapp.net'])
        self.assertIn(lead.name, call['query']['msg'][0])
        self.assertIn('Nile Trading', call['query']['msg'][0])
        self.assertEqual(lead.whats360_log_count, 1)
        log = lead.whats360_log_ids
        self.assertEqual(log.state, 'sent')
        self.assertEqual(log.http_status, 200)
        self.assertEqual(log.attempt_count, 1)
        self.assertTrue(log.name.startswith('W360/'))
        self.assertNotIn('test-token-123', (log.response or '') + (log.error or ''))

    def test_lead_without_phone_is_logged_as_failed(self):
        partner = self.env['res.partner'].create({'name': 'No Phone Ltd'})
        lead = self._create_lead(partner=partner)
        self.assertEqual(CAPTURED, [])
        log = lead.whats360_log_ids
        self.assertEqual(log.state, 'failed')
        self.assertIn('phone', log.error.lower())

    def test_disabled_module_sends_nothing(self):
        self.params.set_param('whats360.enabled', 'False')
        lead = self._create_lead()
        self.assertEqual(CAPTURED, [])
        self.assertFalse(lead.whats360_log_ids)

    def test_missing_credentials_are_reported(self):
        self.params.set_param('whats360.token', '')
        lead = self._create_lead()
        self.assertEqual(CAPTURED, [])
        log = lead.whats360_log_ids
        self.assertEqual(log.state, 'failed')
        self.assertIn('API token', log.error)

    def test_retry_resends_a_failed_message(self):
        self.params.set_param('whats360.token', '')
        lead = self._create_lead()
        log = lead.whats360_log_ids
        self.assertEqual(log.state, 'failed')
        self.params.set_param('whats360.token', 'test-token-123')
        log.action_retry()
        self.assertEqual(log.state, 'sent')
        self.assertEqual(log.attempt_count, 2)
        self.assertEqual(len(CAPTURED), 1)

    def test_lead_without_phone_is_not_retried_forever(self):
        partner = self.env['res.partner'].create({'name': 'No Phone Ltd'})
        lead = self._create_lead(partner=partner)
        log = lead.whats360_log_ids
        log.write({'attempt_count': 3})
        self.env['whats360.message.log']._cron_retry_failed()
        self.assertEqual(log.attempt_count, 3)
        self.assertEqual(CAPTURED, [])
