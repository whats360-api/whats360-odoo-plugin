{
    'name': 'Whats360 Order Alerts',
    'version': '19.0.1.0.0',
    'category': 'Sales/CRM',
    'summary': 'Send a WhatsApp message from your own Whats360 account when a CRM lead or opportunity is created.',
    'description': """
Whats360 Order Alerts
=====================

Sends a WhatsApp message to the customer when a CRM lead or opportunity is
created, using the merchant's own Whats360 account (instance).

The module is a connector: it calls the Whats360 REST API
(``GET /api/v1/send-text``) with the token and instance ID entered by the
administrator. No activation key is required and nothing is sent until the
administrator saves their own credentials.

Every attempt is stored in a delivery log with the HTTP status, the response
body and the error, and failed attempts can be retried from the log or by the
scheduled action.
""",
    'author': 'Whats360',
    'website': 'https://whats360.live',
    'support': 'info@whats360.live',
    'license': 'OPL-1',
    'price': 0.0,
    'currency': 'EUR',
    'depends': ['base', 'web', 'mail', 'crm'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/ir_cron_data.xml',
        'views/whats360_message_log_views.xml',
        'views/crm_lead_views.xml',
        'views/res_config_settings_views.xml',
        'views/whats360_help_templates.xml',
    ],
    'images': [
        'static/description/main_screenshot.png',
        'static/description/screenshot_log.png',
        'static/description/screenshot_settings.png',
        'static/description/screenshot_test_connection.png',
        'static/description/screenshot_log_form.png',
        'static/description/screenshot_log_retry.png',
        'static/description/screenshot_help.png',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
