# Message log (list)

![Message log list](../../whats360_order_alerts/static/description/screenshot_log.png)

## What it is

The list of every send attempt: **Settings > Whats360 > WhatsApp Messages**.

## What it does

- Shows one row per attempt, with the status, the lead, the customer and the phone.
- Lets you filter by Sent or Failed, by today, or group by status and lead.
- Opens a record with the full API answer (see [log-record.md](log-record.md)).

## Columns

| Column | Meaning |
| --- | --- |
| Name | Sequence reference, for example `W360/00009` |
| Created on | When the attempt was logged |
| Lead | The lead or opportunity that triggered it |
| Customer | The customer on the lead |
| Phone | The number as stored on the lead |
| Status | Sent, Failed, or Not sent yet |
| Attempts | How many times it was tried (the scheduled action stops at three) |
| HTTP status | The code returned by the API, hidden by default |

## Steps

1. Open **Settings > Whats360 > WhatsApp Messages**.
2. Use the search bar for a reference, a lead or a phone number.
3. Use **Filters > Failed** to see what needs attention.
4. Click a row to open the record.

## Possible errors

| What you see | Why |
| --- | --- |
| The list is empty | No lead was created since the settings were saved, or the alert switch is off |
| A row stays "Not sent yet" | The send was interrupted; use Send again from the record |
| Attempts stop at 3 | The scheduled action reached its limit for that message |

Back to the [index](../README.md).
