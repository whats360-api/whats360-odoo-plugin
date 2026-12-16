# Test connection

![Test connection notification](../../whats360_order_alerts/static/description/screenshot_test_connection.png)

## What it is

A button in the Whats360 settings block that asks the Whats360 API about the device before you
rely on it. It calls `GET /api/v1/instances/status` with the values currently in the form, so it
works before the settings are saved.

## What it does

- Confirms the token is valid and the instance ID exists on that account.
- Shows a green notification with the HTTP status when it works.
- Shows a warning notification with the reason when it fails, and stays on screen until closed.

## Steps

1. Fill **Instance ID** and **API token**.
2. Click **Test connection**.
3. Read the notification in the top right corner.
4. If it works, save the settings.

## What the notification means

| Notification | Meaning |
| --- | --- |
| "Connection to the Whats360 API works (HTTP 200)" | Token and instance are accepted |
| "Missing Whats360 API token" | The token field is empty |
| "Missing Whats360 instance ID" | The instance field is empty |
| "Connection failed (ConnectionError)" | The Odoo server cannot reach the API base URL |
| "HTTP 401 from the Whats360 API" | The token is wrong or expired |
| "HTTP 404 from the Whats360 API" | The instance ID does not exist on this account |

The test only reads. It never sends a WhatsApp message and it does not change the device state.

Back to the [index](../README.md).
