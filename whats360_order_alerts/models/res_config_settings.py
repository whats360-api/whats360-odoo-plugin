from odoo import api, fields, models

from .whats360_api import DEFAULT_API_URL, DEFAULT_TEMPLATE


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    whats360_enabled = fields.Boolean(
        string='Send WhatsApp alerts on new leads',
        config_parameter='whats360.enabled',
        help='When unchecked nothing is sent and no message is logged.')
    whats360_instance_id = fields.Char(
        string='Instance ID',
        config_parameter='whats360.instance_id',
        help='The WhatsApp device (instance) that sends the message, as shown on '
             'the Whats360 Developers page.')
    whats360_token = fields.Char(
        string='API token',
        config_parameter='whats360.token',
        help='The API token of your Whats360 account. Stored in the database '
             'parameter whats360.token.')
    whats360_api_url = fields.Char(
        string='API base URL',
        config_parameter='whats360.api_url',
        default=DEFAULT_API_URL,
        help='Keep the default unless Whats360 support asks you to change it.')
    whats360_message_template = fields.Text(
        string='Message template',
        default=DEFAULT_TEMPLATE,
        help='Placeholders: {contact_name}, {company_name}, {lead_name}, '
             '{user_name}, {phone}.')

    @api.model
    def get_values(self):
        res = super().get_values()
        params = self.env['ir.config_parameter'].sudo()
        res['whats360_message_template'] = (
            params.get_param('whats360.message_template') or DEFAULT_TEMPLATE)
        return res

    def set_values(self):
        super().set_values()
        self.env['ir.config_parameter'].sudo().set_param(
            'whats360.message_template',
            self.whats360_message_template or DEFAULT_TEMPLATE,
        )

    def _whats360_form_config(self):
        api = self.env['whats360.api']
        config = api._get_config()
        if self.whats360_instance_id:
            config['instance_id'] = self.whats360_instance_id.strip()
        if self.whats360_token:
            config['token'] = self.whats360_token.strip()
        if self.whats360_api_url:
            config['api_url'] = self.whats360_api_url.strip().rstrip('/')
        return config

    def action_whats360_test_connection(self):
        result = self.env['whats360.api']._check_connection(self._whats360_form_config())
        if result['ok']:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': 'Whats360',
                    'message': 'Connection to the Whats360 API works (HTTP %s).' % result['status'],
                    'type': 'success',
                    'sticky': False,
                    'next': {'type': 'ir.actions.act_window_close'},
                },
            }
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Whats360',
                'message': 'Connection failed: %s' % (result['error'] or 'unknown error'),
                'type': 'warning',
                'sticky': True,
            },
        }
