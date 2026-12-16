from odoo import http
from odoo.http import request


class Whats360Help(http.Controller):
    """Serve the module guide inside Odoo, so the documentation is reachable
    from the running instance and not only from the store page."""

    @http.route('/whats360/help', type='http', auth='user', website=False)
    def whats360_help(self, **kwargs):
        return request.render('whats360_order_alerts.whats360_help_page', {})
