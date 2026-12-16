> Per-screen pages: see the [documentation index](README.md). This file is the quick start.

# Whats360 Order Alerts for Odoo 19 - user guide

## 1. Before you start

You need:

- Odoo 19 with the **CRM** app installed.
- A Whats360 account (whats360.live) with a WhatsApp device connected and online.
- The **API token** and the **instance ID** of that device, both on the Developers page of the
  Whats360 dashboard.
- Customer records with a phone number in international format, for example `+20 103 074 1766`.

## 2. Install

Copy the `whats360_order_alerts` folder into an addons directory of the Odoo server, update the
apps list, then install **Whats360 Order Alerts**. CRM is installed automatically if missing.

## 3. Configure

Open **Settings > Whats360 > Settings**.

| Field | What to put there |
| --- | --- |
| Order alerts | The master switch. Off means nothing is sent and nothing is logged. |
| Instance ID | The WhatsApp device that sends the message. |
| API token | The token of the Whats360 account. Stored hidden in the parameter `whats360.token`. |
| Template | The text of the message. Placeholders are listed below. |
| API base URL | Keep `https://whats360.live/api/v1` unless support asks otherwise. |

Click **Test connection**: the module calls `GET /instances/status` with the values in the form,
so they can be checked before saving. Then save.

Template placeholders:

- `{contact_name}` the customer name
- `{company_name}` the customer company, or the customer name when there is none
- `{lead_name}` the lead or opportunity title
- `{user_name}` the salesperson assigned to the lead
- `{phone}` the number used for the send

## 4. What happens when a lead arrives

1. The lead is created by a user, an import or a website form.
2. The module takes the phone: the customer's phone first, then the lead's own phone field.
   Spaces, dashes, brackets and a leading `+` or `00` are removed; fewer than eight digits is
   refused.
3. The template is rendered and `GET /api/v1/send-text` is called with `token`, `instance_id`,
   `jid` and `msg`.
4. The answer is stored in the delivery log and the lead form shows a **WhatsApp** counter.

## 5. Delivery log and retries

**Settings > Whats360 > WhatsApp Messages** lists every attempt: status (Sent / Failed), lead,
customer, phone, HTTP status and attempts. Open a record to read the API response and the error,
and use **Send again** to retry.

A scheduled action retries failed messages every 15 minutes, at most three attempts per message,
so a wrong number does not loop forever.

## 6. Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| "Missing Whats360 API token" | The token is empty. Fill it in Settings and save. |
| "The lead has no usable phone number" | No phone on the customer or the lead, or fewer than eight digits. |
| HTTP 401 | Wrong or expired token. Copy it again from the dashboard. |
| HTTP 403 | The monthly limit of the plan is reached. |
| HTTP 404 | The instance ID does not exist on this account. |
| Connection failed | The Odoo server cannot reach the API base URL. Check outbound HTTPS. |

The API token is never written to the log or the server log; it is masked before anything is
stored.

## 7. Uninstall

Uninstalling removes the module and its tables, including the delivery log. The token stays in
the system parameter `whats360.token`; delete it in Settings > Technical > System Parameters if
it should go.

## Support

info@whats360.live - WhatsApp +20 103 074 1766
