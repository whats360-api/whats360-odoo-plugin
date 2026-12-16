import logging

from odoo import api, fields, models

_logger = logging.getLogger(__name__)

MAX_ATTEMPTS = 3


class Whats360MessageLog(models.Model):
    _name = 'whats360.message.log'
    _description = 'Whats360 WhatsApp Message'
    _order = 'create_date desc, id desc'

    name = fields.Char(default='/', required=True, readonly=True, copy=False)
    lead_id = fields.Many2one('crm.lead', string='Lead', ondelete='cascade', index=True)
    partner_id = fields.Many2one('res.partner', string='Customer', ondelete='set null')
    phone = fields.Char(string='Phone')
    jid = fields.Char(string='WhatsApp chat ID', readonly=True, copy=False)
    message = fields.Text(readonly=True, copy=False)
    api_url = fields.Char(string='API base URL', readonly=True, copy=False)
    state = fields.Selection(
        [('draft', 'Not sent yet'), ('sent', 'Sent'), ('failed', 'Failed')],
        string='Status', default='draft', required=True, readonly=True, copy=False,
    )
    http_status = fields.Integer(string='HTTP status', readonly=True, copy=False)
    response = fields.Text(string='API response', readonly=True, copy=False)
    error = fields.Text(readonly=True, copy=False)
    attempt_count = fields.Integer(string='Attempts', default=0, readonly=True, copy=False)
    last_attempt = fields.Datetime(string='Last attempt', readonly=True, copy=False)
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', '/') == '/':
                vals['name'] = self.env['ir.sequence'].next_by_code('whats360.message.log') or '/'
        return super().create(vals_list)

    def _perform_send(self, config=None):
        api = self.env['whats360.api']
        for log in self:
            result = api._send_text(log.phone, log.message, config=config)
            log.write({
                'jid': result['jid'],
                'http_status': result['status'],
                'response': result['body'],
                'error': result['error'],
                'state': 'sent' if result['ok'] else 'failed',
                'attempt_count': log.attempt_count + 1,
                'last_attempt': fields.Datetime.now(),
            })
            if result['ok']:
                _logger.info('Whats360: message %s sent for lead %s', log.name, log.lead_id.id)
            else:
                _logger.warning('Whats360: message %s failed for lead %s (%s)',
                                log.name, log.lead_id.id, result['error'])
        return True

    def action_retry(self):
        self._perform_send()
        return True

    @api.model
    def _cron_retry_failed(self):
        logs = self.search([
            ('state', '=', 'failed'),
            ('attempt_count', '<', MAX_ATTEMPTS),
        ], limit=20, order='id')
        if logs:
            logs._perform_send()
        return True
