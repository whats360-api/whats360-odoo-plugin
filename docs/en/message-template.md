# Message template and placeholders

![Template field](../../whats360_order_alerts/static/description/screenshot_settings.png)

## What it is

A text field in the Whats360 settings that holds the message body. Before every send, the
placeholders are replaced with values from the lead.

## What it does

- Keeps the wording in one place, so nobody edits code to change the message.
- Supports five placeholders; anything else is sent as written.
- Is rendered per lead, so two leads never share the same text.

## Placeholders

| Placeholder | Replaced with | Empty when |
| --- | --- | --- |
| `{contact_name}` | Customer name | The lead has no customer |
| `{company_name}` | Customer company, or the customer name | Both are empty |
| `{lead_name}` | Lead or opportunity title | Never |
| `{user_name}` | Salesperson assigned to the lead | The lead has no salesperson |
| `{phone}` | The number used for the send | The lead has no usable phone |

## Steps

1. Open **Settings > Whats360 > Settings**.
2. Edit the **Template** field. Line breaks are kept.
3. Use only the placeholders from the table above.
4. Save, then create a test lead to see the result in the delivery log.

## Possible errors

| What you see | Why | Fix |
| --- | --- | --- |
| The message arrives with `{lead_name}` inside | The braces were changed, for example `{{lead_name}}` | Use single braces exactly as listed |
| The message is empty | The template was cleared | Write a template or reset the field to the default |
| Arabic text looks reversed in the log | The browser font, not the data | The message is stored correctly; check it on WhatsApp |

Back to the [index](../README.md).
