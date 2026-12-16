# Lead form and the WhatsApp counter

![Lead form with the WhatsApp counter](../../whats360_order_alerts/static/description/main_screenshot.png)

## What it is

A counter button on the lead and opportunity form, next to the other smart buttons.

## What it does

- Shows how many WhatsApp messages belong to that lead.
- Opens the filtered message log for that lead with one click.
- Stays hidden while the lead has no messages.

## Steps

1. Open **CRM** and pick a lead or an opportunity.
2. Look for the **WhatsApp** button with a number in the top right of the form.
3. Click it to see only that lead's messages.

## Fields involved

| Field | Meaning |
| --- | --- |
| `whats360_log_ids` | The messages of this lead, one row per attempt |
| `whats360_log_count` | The number shown on the button |

## Possible errors

| What you see | Why | Fix |
| --- | --- | --- |
| No WhatsApp button | The lead has no message yet, or the alert switch is off | Create a lead with a phone after saving the settings |
| The count is higher than the messages you sent | Each retry is a separate attempt row | Open the list to see the attempts |

Back to the [index](../README.md).
