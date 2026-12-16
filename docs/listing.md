# Store listing copy - Odoo Apps (apps.odoo.com)

## Fields

| Field | Value |
| --- | --- |
| Module name (manifest `name`) | Whats360 Order Alerts (21 characters) |
| Technical name | whats360_order_alerts |
| Version | 19.0.1.0.0 |
| Category | Sales/CRM |
| License | OPL-1 |
| Price | Free (0) |
| Currency | EUR |
| Support email | info@whats360.live |
| Website | https://whats360.live |
| Series | 19.0 (branch 19.0) |

## Summary (one line, used by the store)

Send a WhatsApp message from your own Whats360 account when a CRM lead or opportunity is created.

## Description (static/description/index.html)

The page is already written in `whats360_order_alerts/static/description/index.html`. Its
sections: what it does, how it works, configuration, delivery log, placeholders, requirements,
data and privacy, support, license.

Rules it follows, from the Apps FAQ:

- No external hyperlinks anywhere in the description. The only link is a `mailto:` to the
  support address, which the store allows. Website and WhatsApp number are written as plain
  text, not as links.
- Images are PNG and live in `static/description/`.
- The description states plainly that customer name, phone and message are sent to the Whats360
  API over HTTPS, and that the module is a connector to the merchant's own account, not an
  activation key.

## Images

| File | Content |
| --- | --- |
| `static/description/icon.png` | 140x140 icon |
| `static/description/main_screenshot.png` | lead form with the WhatsApp counter (1440x900) |
| `static/description/screenshot_settings.png` | Settings > Whats360 |
| `static/description/screenshot_log.png` | delivery log with sent and failed rows |

All three screenshots come from a running Odoo 19 instance with the module installed, a real
lead creation and a mock API endpoint on the same machine.

## Documentation tab

`whats360_order_alerts/doc/index.rst` - valid RST, loaded automatically by the store.

## Submission checklist

- [x] Module installs on Odoo 19 Community (Docker-equivalent local build, see publish-log).
- [x] Tests pass.
- [x] Manifest complete: name, version, license, depends, summary, category, support email, price.
- [x] No external links in the description.
- [x] Icon and screenshots present.
- [x] RST documentation present.
- [ ] Repository registered on apps.odoo.com (needs the user's go-ahead and a GitHub push).
