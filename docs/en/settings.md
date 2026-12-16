# Settings screen

![Whats360 settings](../../whats360_order_alerts/static/description/screenshot_settings.png)

## What it is

The single screen where a Whats360 account is connected to Odoo: **Settings > Whats360 > Settings**.
Only administrators (`base.group_system`) see it.

## What it does

- Turns the alert on or off without deleting the credentials.
- Stores the instance ID, the API token, the API base URL and the message template.
- Runs the connection test (see [test-connection.md](test-connection.md)).
- Links to the in-app guide (see [help-page.md](help-page.md)).

## Steps

1. Open **Settings** from the apps menu.
2. Pick **Whats360** in the left sidebar.
3. Tick **Order alerts**.
4. Fill **Instance ID** and **API token** from the Whats360 Developers page.
5. Click **Test connection** and check the notification.
6. Click the disk icon to save.

## Fields

| Field | Type | Stored in | Notes |
| --- | --- | --- | --- |
| Order alerts | switch | `whats360.enabled` | Off means nothing is sent and nothing is logged |
| Instance ID | text | `whats360.instance_id` | The WhatsApp device that sends |
| API token | password field | `whats360.token` | Masked on screen, never shown again |
| Template | text | `whats360.message_template` | Placeholders in [message-template.md](message-template.md) |
| API base URL | text | `whats360.api_url` | Default `https://whats360.live/api/v1` |
| Module guide | link | none | Opens `/whats360/help` |

## Possible errors

| What you see | Why | Fix |
| --- | --- | --- |
| The Whats360 block is missing | Your user is not an administrator | Ask an admin, or add the user to Settings access |
| Values disappear after save | The record was discarded, not saved | Use the disk icon, not the browser back button |
| The token looks empty after saving | It is a password field, so it shows dots or nothing | That is normal; use Test connection to verify it |

Back to the [index](../README.md).
