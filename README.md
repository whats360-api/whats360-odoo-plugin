# Whats360 Order Alerts for Odoo

WhatsApp alerts for Odoo CRM: when a lead or opportunity is created, the module sends a
WhatsApp text to the customer through the merchant's own Whats360 account, and records the
delivery result on the lead.

![The WhatsApp counter on a lead](whats360_order_alerts/static/description/main_screenshot.png)

- Module: `whats360_order_alerts`
- Platform: Odoo 19 (Community and Enterprise)
- License: OPL-1 (proprietary, free of charge)
- Vendor: Whats360, https://whats360.live
- Store page: https://apps.odoo.com/apps/modules/19.0/whats360_order_alerts
- Repository layout: one branch per Odoo series (`19.0`, then `20.0`)

## Contents

- [Features](#features)
- [How it works](#how-it-works)
- [Requirements](#requirements)
- [Install](#install)
- [Configure](#configure)
- [Documentation, one page per screen](#documentation-one-page-per-screen)
- [Delivery log and retries](#delivery-log-and-retries)
- [Data and privacy](#data-and-privacy)
- [Tests](#tests)
- [FAQ](#faq)
- [Repository layout](#repository-layout)
- [Support](#support)

## Features

- Sends a WhatsApp text through the Whats360 API when a lead or opportunity is created.
- Uses your own Whats360 instance and token. Nothing is sent until you save them.
- Fills the message from a template: customer name, company, lead title, salesperson, phone.
- Writes the result to a delivery log: HTTP status, API response, error, number of attempts.
- Retries failed messages from the log, or automatically every 15 minutes, three attempts each.
- Adds a WhatsApp counter on the lead form that opens that lead's messages.
- Ships an in-app guide at `/whats360/help`, in English and Arabic.
- Hides the API token everywhere: masked in the UI, masked before anything is logged.

## How it works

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

1. **Settings > Whats360 > Settings**.
2. Tick **Order alerts**.
3. Fill **Instance ID** and **API token**, then click **Test connection**.
4. Adjust the **Template** if needed, and save.

Step by step, with screenshots: [docs/en/settings.md](docs/en/settings.md) and
[docs/en/test-connection.md](docs/en/test-connection.md).

## Documentation, one page per screen

| Screen or action | English | العربية |
| --- | --- | --- |
| Settings | [settings.md](docs/en/settings.md) | [settings.md](docs/ar/settings.md) |
| Test connection | [test-connection.md](docs/en/test-connection.md) | [test-connection.md](docs/ar/test-connection.md) |
| Template and placeholders | [message-template.md](docs/en/message-template.md) | [message-template.md](docs/ar/message-template.md) |
| Message log list | [message-log.md](docs/en/message-log.md) | [message-log.md](docs/ar/message-log.md) |
| Log record form | [log-record.md](docs/en/log-record.md) | [log-record.md](docs/ar/log-record.md) |
| Send again and the scheduled retry | [retry.md](docs/en/retry.md) | [retry.md](docs/ar/retry.md) |
| Lead form counter | [lead-counter.md](docs/en/lead-counter.md) | [lead-counter.md](docs/ar/lead-counter.md) |
| In-app guide `/whats360/help` | [help-page.md](docs/en/help-page.md) | [help-page.md](docs/ar/help-page.md) |

Full index: [docs/README.md](docs/README.md). Quick start in one file:
[docs/en.md](docs/en.md) and [docs/ar.md](docs/ar.md). Module reference for the store:
[whats360_order_alerts/doc/index.rst](whats360_order_alerts/doc/index.rst).

## Delivery log and retries

**Settings > Whats360 > WhatsApp Messages** stores every attempt with the HTTP status, the API
response and the error. A failed message can be sent again from its form; a scheduled action
retries failed messages every 15 minutes, at most three attempts per message. The API token is
never written to the log.

Details: [docs/en/message-log.md](docs/en/message-log.md), [docs/en/log-record.md](docs/en/log-record.md),
[docs/en/retry.md](docs/en/retry.md).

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

## FAQ

**Do I need an activation key?**
No. You need a Whats360 account with an API token and an instance ID. The module does not create
an account and does not phone home.

**Will it work on Odoo Online?**
No. Odoo Online does not run third-party modules that contain Python. Use Odoo Community,
Odoo Enterprise or Odoo.sh.

**What happens if the API is down?**
The lead is still created. The attempt is stored as Failed with the reason, and the scheduled
action retries it up to three times.

**Can I change the message?**
Yes, in the settings. Use the five placeholders listed in
[docs/en/message-template.md](docs/en/message-template.md).

**Where is the token stored?**
In the system parameter `whats360.token`, visible to administrators only. It is masked before
anything is written to the log.

## Repository layout

```
whats360_order_alerts/   the module (manifest, models, views, data, tests, doc/index.rst)
docs/README.md           documentation index, English and Arabic
docs/en/                 one page per screen, English
docs/ar/                 one page per screen, Arabic
docs/en.md, docs/ar.md   quick start guides
docs/listing.md          the store listing copy
docs/publish-log.md      what was published where, and what is still open
docs/support-contact.md  support channels
entity.json              machine-readable summary of this release
SECURITY.md              the rules enforced by the pii-guard check
scripts/, .githooks/     the guard that blocks a banned personal number
dist/                    the module zip and the entity zip
```

## Support

info@whats360.live — WhatsApp +20 103 074 1766 — https://whats360.live
