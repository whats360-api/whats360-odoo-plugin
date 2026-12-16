# Log record (form)

![Log record](../../whats360_order_alerts/static/description/screenshot_log_form.png)

## What it is

The form of one delivery attempt, opened from the message log list.

## What it does

- Shows what was sent, to which number, and what the API answered.
- Holds the error text when the send failed.
- Carries the **Send again** button (see [retry.md](retry.md)).

## Fields

| Field | Meaning |
| --- | --- |
| Lead, Customer | The records behind the message |
| Phone | The number as stored on the lead |
| WhatsApp chat ID | The `jid` used in the request, `<number>@s.whatsapp.net` |
| HTTP status | The code returned by the API, `0` when the request never left |
| Attempts | Number of tries so far |
| Last attempt | When the last try happened |
| API base URL | The endpoint that was called |
| Message | The rendered text that was sent |
| API response | The raw answer from Whats360, truncated at 4000 characters |
| Error | Why it failed, in plain words |

The API token is never stored here: it is masked before anything is written.

## Steps

1. Open the message log and click a row.
2. Read **API response** to see the message id Whats360 returned.
3. Read **Error** when the status is Failed.
4. Use **Send again** if you want to retry now.

## Possible errors

| What you see | Why | Fix |
| --- | --- | --- |
| "The lead has no usable phone number" | No phone on the customer or the lead, or fewer than eight digits | Fill the phone on the lead and use Send again |
| "Missing Whats360 API token" | The token was empty when the lead was created | Fill it in Settings and use Send again |
| HTTP 401 in the response | The token was wrong at that moment | Copy the token again, then Send again |

Back to the [index](../README.md).
