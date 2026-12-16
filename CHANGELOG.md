# Changelog

## 19.0.1.0.0 - 16 December 2026

First build for Odoo 19.

- Sends a WhatsApp text through the Whats360 API when a `crm.lead` is created.
- Settings page (Settings > Whats360) for the switch, instance ID, API token, template and API
  base URL, with a Test connection button.
- Delivery log model `whats360.message.log` with HTTP status, API response, error, attempts, and
  a retry button.
- Scheduled action retrying failed messages every 15 minutes, maximum three attempts.
- WhatsApp counter on the lead form.
- Eight tests against a local mock of the API.
