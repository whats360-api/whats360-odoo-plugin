==========================
Whats360 Order Alerts
==========================

Send a WhatsApp message from your own Whats360 account when a lead or
opportunity is created in Odoo CRM.

The module is a connector. It calls the Whats360 REST API
(``GET https://whats360.live/api/v1/send-text``) with the API token and the
instance ID that the administrator enters in the settings. Nothing is sent
until those two values are saved, and no activation key is needed.

Configuration
=============

#. Install the module. It depends on *CRM*, which is installed automatically.
#. Open *Settings > Whats360 > Settings*.
#. Tick **Order alerts**.
#. Paste the **Instance ID** and the **API token** of your Whats360 account.
   Both are shown on the Developers page of the Whats360 dashboard.
#. Click **Test connection** to check the credentials against the API. The
   test calls ``GET /instances/status``.
#. Save.

Message template
================

The template is a plain text field. These placeholders are replaced before the
message is sent:

==================  =========================================
Placeholder         Value
==================  =========================================
``{contact_name}``  Customer name on the lead
``{company_name}``  Customer company, or the customer name
``{lead_name}``     Lead or opportunity title
``{user_name}``     Salesperson assigned to the lead
``{phone}``         Phone number used for the send
==================  =========================================

Delivery log
============

Every attempt is stored in *Settings > Whats360 > WhatsApp Messages* with the
HTTP status, the API response and the error. A failed message can be sent
again from the log form, and a scheduled action retries failed messages every
15 minutes, at most three attempts per message.

The log never contains the API token.

Phone numbers
=============

The number is taken from the customer's phone, then from the lead's own phone
field. It is reduced to digits, a
leading ``00`` is dropped, and the result is used as
``<number>@s.whatsapp.net``. A number with fewer than eight digits is refused
and the log records why.

Privacy
=======

When an alert is sent, the customer name, the phone number and the rendered
message leave your Odoo database and are sent over HTTPS to the Whats360 API.
The API token is stored in the Odoo database (system parameter
``whats360.token``) and is only sent to the API base URL configured in the
settings. The module collects nothing else and sends nothing anywhere else.

Support
=======

info@whats360.live
