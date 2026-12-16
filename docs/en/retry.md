# Send again and the scheduled retry

![Send again button](../../whats360_order_alerts/static/description/screenshot_log_retry.png)

## What it is

Two ways to retry a failed message: the **Send again** button on a log record, and a scheduled
action that retries failed messages every 15 minutes.

## What it does

- The button sends the same stored message to the same number immediately.
- The scheduled action picks up to 20 failed messages, three attempts each, and stops after that.
- Both update the same record, so the history stays in one place.

## Steps, manual retry

1. Open **Settings > Whats360 > WhatsApp Messages**.
2. Filter on **Failed**.
3. Open the record and read the error.
4. Fix the cause (the phone on the lead, or the token in Settings).
5. Click **Send again**.

## Steps, scheduled retry

1. Open **Settings > Technical > Scheduled Actions**.
2. Search for `Whats360: retry failed WhatsApp messages`.
3. Check it is active and runs every 15 minutes.
4. Run it manually with **Run Manually** to retry now.

## Possible errors

| What you see | Why | Fix |
| --- | --- | --- |
| The button is missing | The record is already Sent | Nothing to retry |
| Attempts go up but the status stays Failed | The cause was not fixed yet | Fix the phone or the token first |
| Nothing happens on the scheduled action | It is deactivated after repeated failures | Check the action's log and reactivate it |

Back to the [index](../README.md).
