# The in-app guide (/whats360/help)

![The in-app guide](../../whats360_order_alerts/static/description/screenshot_help.png)

## What it is

A page served by the module itself at `/whats360/help`, in English and Arabic, reachable from
**Settings > Whats360 > Help > Open the guide**.

## What it does

- Puts the documentation inside the running instance, not only on the store page.
- Covers configuration, placeholders, the delivery log, phone rules, privacy and support.
- Needs no internet connection and no login beyond the normal Odoo session.

## Steps

1. Open **Settings > Whats360 > Settings**.
2. Scroll to the **Help** block.
3. Click **Open the guide**. It opens in a new tab.
4. Share the URL with the team if needed: `https://your-odoo.example.com/whats360/help`.

## Possible errors

| What you see | Why | Fix |
| --- | --- | --- |
| The page asks for a login | The route requires a logged-in user | Sign in to Odoo first |
| 404 | The module was updated but the server was not restarted | Restart the Odoo service and upgrade the module |
| The Arabic half looks left aligned | A custom theme overrides `dir="rtl"` | Report it to support with the theme name |

Back to the [index](../README.md).
