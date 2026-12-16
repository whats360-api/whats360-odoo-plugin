# Whats360 Order Alerts for Odoo

WhatsApp alerts for Odoo CRM: when a lead or opportunity is created, the module sends a
WhatsApp text to the customer through the merchant's own Whats360 account, and records the
delivery result on the lead.

- Module: `whats360_order_alerts`
- Platform: Odoo 19 (Community and Enterprise)
- License: OPL-1 (proprietary, free of charge)
- Vendor: Whats360, https://whats360.live
- Repository layout: one branch per Odoo series (`19.0`, then `20.0`)

## What it does

1. A lead or opportunity is created in Odoo CRM.
2. The module reads the customer phone (customer phone, then the lead's own phone field).
3. It renders the message template and calls `GET https://whats360.live/api/v1/send-text`
   with the instance ID and API token saved by the administrator.
4. The result is written to the delivery log with the HTTP status and the API answer, and a
   counter on the lead form opens that lead's messages.

Nothing is sent until an administrator saves their own instance ID and token. The module is a
connector to a service the merchant already subscribes to; it is not an activation key and it
does not create a Whats360 account.

## Requirements

- Odoo 19, Community or Enterprise, with the CRM app.
- A Whats360 account with a connected WhatsApp device.
- An API token and an instance ID from the Whats360 Developers page.
- Outbound HTTPS from the Odoo server to the Whats360 API.

## Install

```bash
# copy the module into an addons directory, then
odoo-bin -d YOUR_DB -i whats360_order_alerts --stop-after-init
```

## Configure

1. Settings > Whats360 > Settings.
2. Tick **Order alerts**.
3. Fill **Instance ID** and **API token**, click **Test connection** (calls `GET /instances/status`).
4. Adjust the **Template** if needed, then Save.

Placeholders: `{contact_name}`, `{company_name}`, `{lead_name}`, `{user_name}`, `{phone}`.

## Delivery log

Settings > Whats360 > WhatsApp Messages. Every attempt is stored with the HTTP status, the API
response and the error. A failed message can be sent again from its form; a scheduled action
retries failed messages every 15 minutes, up to three attempts per message. The API token is
never written to the log.

## Data and privacy

When an alert is sent, the customer name, the phone number and the rendered message leave the
Odoo database and are sent over HTTPS to the Whats360 API, which is how a WhatsApp message gets
delivered. The API token is stored in the Odoo database (system parameter `whats360.token`),
is visible to administrators only, and is sent only to the configured API base URL. The module
collects nothing else and has no telemetry.

## Tests

The module ships Odoo tests that run against a local mock of the Whats360 API, so no message
leaves the machine:

```bash
odoo-bin -d YOUR_DB --addons-path=... -u whats360_order_alerts \
  --test-enable --test-tags /whats360_order_alerts --stop-after-init
```

Eight tests cover phone normalisation, the exact request shape, a send triggered by a lead
creation, a lead without a phone, the disabled switch, missing credentials, a manual retry, and
the retry limit.

## Repository layout

```
whats360_order_alerts/   the module (manifest, models, views, data, tests, doc/index.rst)
docs/en.md               user guide, English
docs/ar.md               user guide, Arabic
docs/listing.md          the store listing copy
docs/publish-log.md      what was published where, and what is still open
docs/support-contact.md  support channels
entity.json              machine-readable summary of this release
```

## Support

info@whats360.live - WhatsApp +20 103 074 1766
