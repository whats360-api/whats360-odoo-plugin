import logging

from odoo import api, fields, models

_logger = logging.getLogger(__name__)


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    whats360_log_ids = fields.One2many(
        'whats360.message.log', 'lead_id', string='WhatsApp Messages')
    whats360_log_count = fields.Integer(
        string='WhatsApp Count', compute='_compute_whats360_log_count')

    @api.depends('whats360_log_ids')
    def _compute_whats360_log_count(self):
        for lead in self:
            lead.whats360_log_count = len(lead.whats360_log_ids)

    @api.model_create_multi
    def create(self, vals_list):
        leads = super().create(vals_list)
        if not self.env.context.get('whats360_skip_notify'):
            leads._whats360_notify_customer()
        return leads

    def _whats360_notify_customer(self):
        """Send the WhatsApp alert for every lead, never breaking the create."""
        api = self.env['whats360.api'].sudo()
        for lead in self:
            try:
                with self.env.cr.savepoint():
                    api._send_for_lead(lead)
            except Exception:
                _logger.exception('Whats360: could not send the alert for lead %s', lead.id)
        return True

    def action_view_whats360_logs(self):
        self.ensure_one()
        action = self.env['ir.actions.act_window']._for_xml_id(
            'whats360_order_alerts.action_whats360_message_log')
        action['domain'] = [('lead_id', '=', self.id)]
        action['context'] = {
            'default_lead_id': self.id,
            'default_partner_id': self.partner_id.id,
        }
        return action
