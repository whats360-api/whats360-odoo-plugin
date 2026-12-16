import logging
import re

import requests

from odoo import api, models

_logger = logging.getLogger(__name__)

DEFAULT_API_URL = 'https://whats360.live/api/v1'
DEFAULT_TEMPLATE = (
    'Hello {contact_name},\n\n'
    'Thank you for contacting {company_name}. '
    'We received your request "{lead_name}" and a member of our team will get back to you shortly.'
)
SEND_TEXT_PATH = '/send-text'
STATUS_PATH = '/instances/status'


class Whats360Api(models.AbstractModel):
    """Thin client around the Whats360 REST API.

    Every call reads its credentials from ``ir.config_parameter`` so that the
    merchant's token is never stored in the source code.
    """

    _name = 'whats360.api'
    _description = 'Whats360 API Client'

    # ------------------------------------------------------------------
    # Configuration
    # ------------------------------------------------------------------
    @api.model
    def _get_config(self):
        params = self.env['ir.config_parameter'].sudo()
        api_url = (params.get_param('whats360.api_url') or DEFAULT_API_URL).strip().rstrip('/')
        return {
            'enabled': str(params.get_param('whats360.enabled') or '').lower() in ('true', '1'),
            'instance_id': (params.get_param('whats360.instance_id') or '').strip(),
            'token': (params.get_param('whats360.token') or '').strip(),
            'api_url': api_url or DEFAULT_API_URL,
            'template': params.get_param('whats360.message_template') or DEFAULT_TEMPLATE,
        }

    @api.model
    def _missing_config(self, config):
        missing = []
        if not config.get('instance_id'):
            missing.append('instance ID')
        if not config.get('token'):
            missing.append('API token')
        return missing

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    @api.model
    def _normalize_phone(self, phone):
        """Return the phone number as digits only, or '' when unusable.

        ``+20 103 074 1766``, ``00201030741766`` and ``0020-103-074-1766`` all
        become ``201030741766``.
        """
        if not phone:
            return ''
        digits = re.sub(r'[^0-9]', '', str(phone))
        if digits.startswith('00'):
            digits = digits[2:]
        if len(digits) < 8:
            return ''
        return digits

    @api.model
    def _build_jid(self, phone):
        digits = self._normalize_phone(phone)
        return '%s@s.whatsapp.net' % digits if digits else ''

    @api.model
    def _render_message(self, template, values):
        text = template or DEFAULT_TEMPLATE
        for key, value in values.items():
            text = text.replace('{%s}' % key, value or '')
        return text

    @api.model
    def _lead_values(self, lead):
        partner = lead.partner_id
        company_name = partner.commercial_company_name or partner.name or ''
        return {
            'contact_name': partner.name or lead.contact_name or '',
            'company_name': company_name,
            'lead_name': lead.name or '',
            'user_name': lead.user_id.name or '',
            'phone': partner.phone or lead.phone or '',
        }

    @api.model
    def _lead_phone(self, lead):
        partner = lead.partner_id
        return partner.phone or lead.phone or ''

    @api.model
    def _build_request(self, config, phone, message):
        """Build the send-text request without performing it."""
        return {
            'method': 'GET',
            'url': '%s%s' % (config['api_url'], SEND_TEXT_PATH),
            'params': {
                'token': config['token'],
                'instance_id': config['instance_id'],
                'jid': self._build_jid(phone),
                'msg': message,
            },
        }

    @api.model
    def _scrub(self, text, config):
        """Remove the token from anything that is about to be logged."""
        token = config.get('token')
        if text and token:
            text = str(text).replace(token, '***')
        return text or ''

    # ------------------------------------------------------------------
    # HTTP
    # ------------------------------------------------------------------
    @api.model
    def _send_text(self, phone, message, config=None, timeout=15):
        """Call ``GET /send-text`` and return a result dictionary.

        The result never contains the API token, so it is safe to store.
        """
        config = config or self._get_config()
        request = self._build_request(config, phone, message)
        result = {
            'ok': False,
            'status': 0,
            'body': '',
            'error': '',
            'jid': request['params']['jid'],
            'url': request['url'],
        }
        missing = self._missing_config(config)
        if missing:
            result['error'] = 'Missing Whats360 %s. Fill it in Settings > Whats360.' % ' and '.join(missing)
            return result
        if not request['params']['jid']:
            result['error'] = 'The lead has no usable phone number.'
            return result
        try:
            response = requests.get(request['url'], params=request['params'], timeout=timeout)
        except requests.RequestException as error:
            result['error'] = 'Connection failed (%s)' % type(error).__name__
            _logger.warning('Whats360 send failed: %s', result['error'])
            return result
        result['status'] = response.status_code
        result['body'] = (response.text or '')[:4000]
        payload = None
        try:
            payload = response.json()
        except ValueError:
            payload = None
        if isinstance(payload, dict) and payload.get('success') is False:
            result['error'] = payload.get('error') or 'The Whats360 API returned success=false.'
        elif response.status_code >= 400:
            result['error'] = 'HTTP %s from the Whats360 API.' % response.status_code
        else:
            result['ok'] = True
        return result

    @api.model
    def _check_connection(self, config=None):
        """Call ``GET /instances/status`` to verify token and instance."""
        config = config or self._get_config()
        result = {'ok': False, 'status': 0, 'body': '', 'error': ''}
        missing = self._missing_config(config)
        if missing:
            result['error'] = 'Missing Whats360 %s.' % ' and '.join(missing)
            return result
        url = '%s%s' % (config['api_url'], STATUS_PATH)
        params = {'token': config['token'], 'instance_id': config['instance_id']}
        try:
            response = requests.get(url, params=params, timeout=15)
        except requests.RequestException as error:
            result['error'] = 'Connection failed (%s)' % type(error).__name__
            return result
        result['status'] = response.status_code
        result['body'] = (response.text or '')[:1000]
        if response.status_code >= 400:
            result['error'] = 'HTTP %s from the Whats360 API.' % response.status_code
        else:
            result['ok'] = True
        return result

    # ------------------------------------------------------------------
    # Business entry point
    # ------------------------------------------------------------------
    @api.model
    def _send_for_lead(self, lead):
        """Send the alert for one lead and write the delivery log."""
        config = self._get_config()
        if not config['enabled']:
            return self.env['whats360.message.log']
        phone = self._lead_phone(lead)
        message = self._render_message(config['template'], self._lead_values(lead))
        log = self.env['whats360.message.log'].sudo().create({
            'lead_id': lead.id,
            'partner_id': lead.partner_id.id,
            'phone': phone,
            'message': message,
            'api_url': config['api_url'],
        })
        log._perform_send(config=config)
        return log
