# Publish log

Record of what was published, where, and what is still open. No secret values here, only where
each one lives.

## Odoo Apps - Whats360 Order Alerts

### Account

| Field | Value |
| --- | --- |
| Platform | Odoo Apps Store (apps.odoo.com) |
| Account | info@whats360.live (display name Whats360) |
| Account created | 16 Dec 2026, 12:23 EET |
| Plan | none. Free account, no subscription, no card on file |
| Dashboards | https://www.odoo.com/my and https://apps.odoo.com/apps/dashboard |
| Password | Vault entry "Odoo — Whats360 (info@whats360.live)", sites odoo.com |

### Module

| Field | Value |
| --- | --- |
| Module | whats360_order_alerts |
| Name | Whats360 Order Alerts |
| Version | 19.0.1.0.0 |
| License | OPL-1 |
| Price | 0 (free) |
| Category | Sales/CRM |
| Depends | base, web, mail, crm |
| Repository | https://github.com/whats360-api/whats360-odoo-plugin |
| Branch | 19.0 |
| Support | info@whats360.live |

### Repository registration on apps.odoo.com

| Field | Value |
| --- | --- |
| Registered at | 16 Dec 2026, 12:27 EET |
| URL submitted | ssh://git@github.com/whats360-api/whats360-odoo-plugin.git#19.0 |
| Status | Active (scan done 16 Dec 2026, 12:42 EET) |
| Scan | run 16 Dec 2026, 12:40 EET, queued then completed, no warning shown on the dashboard |
| Published listing | published 16 Dec 2026, 12:42 EET ("This module is currently published") |
| Public listing URL | https://apps.odoo.com/apps/modules/19.0/whats360_order_alerts |

### Verification done before any publication

| Check | When (EET) | Result |
| --- | --- | --- |
| Module install on Odoo 19.0 Community build | 16 Dec 2026, 12:11 | registry loaded, no error |
| Odoo unit tests | 16 Dec 2026, 12:13 | 8 tests, 0 failed, 0 error |
| Live API test with the real Whats360 account | 16 Dec 2026, 12:28 | HTTP 200, log W360/00009 Sent, message id 3EB0357F1908AC3617E662 |
| Live test recipient | 16 Dec 2026, 12:28 | +201030741766 (business number), sender device "Whats360 Otp" |
| Module guide inside the running instance | 16 Dec 2026 | /whats360/help, reachable from Settings > Whats360 > Help |

The live test created lead "Whats360 live test - Odoo 19.0.1.0.0" on the local Odoo 19.0 build,
which called `GET https://whats360.live/api/v1/send-text` and stored the full API response in the
delivery log.

### Published versions

| Version | Date (EET) | Status | Notes |
| --- | --- | --- | --- |
| 19.0.1.0.0 | 16 Dec 2026 | Published on Odoo Apps, free | First build, live test passed, scan clean |

### Repository guard

`.github/workflows/pii-guard.yml` fails a push that contains a banned personal number. The list
lives in the repository secret `BANNED_NUMBERS` (added 16 Dec 2026, value never written anywhere
else). Runs #1 and #2 failed because the secret did not exist yet; runs #3 and #4 on commit
6ff00da completed successfully. `scripts/pii-guard.sh` and `.githooks/pre-commit` do the same
check before a commit; enable the hook with `git config core.hooksPath .githooks`.

### Documentation set

| Item | Where |
| --- | --- |
| One page per screen, English | docs/en/ (8 pages) |
| One page per screen, Arabic | docs/ar/ (8 pages) |
| Documentation index | docs/README.md |
| Quick start guides | docs/en.md, docs/ar.md |
| Store description | whats360_order_alerts/static/description/index.html |
| Module reference (Documentation tab) | whats360_order_alerts/doc/index.rst |
| In-app guide | /whats360/help |
| Screenshots | static/description/ (7, all at the top level so the store gallery shows them) |

Written in commit ce0d004. The manifest `images` key lists all seven screenshots, with
main_screenshot.png first so it stays the store cover.

### Store gallery fix

The four documentation screenshots were first published under static/description/docs/.
The store scan copied the files to its CDN but the public module page did not show them: the
page renders the images referenced from static/description/index.html, and that file only had
the three original screenshots. The manifest `images` key picks the store cover, it does not
add images to the page body.

Fix, in one commit:

- Moved the four screenshots to the top level of static/description/ and renamed them to match
  the existing screenshot_*.png pattern:

| Old | New |
| --- | --- |
| static/description/docs/test-connection.png | static/description/screenshot_test_connection.png |
| static/description/docs/log-form.png | static/description/screenshot_log_form.png |
| static/description/docs/log-retry.png | static/description/screenshot_log_retry.png |
| static/description/docs/help-page.png | static/description/screenshot_help.png |

- Added a Screenshots section to static/description/index.html that embeds the four new
  screenshots with captions, so the public module page shows all seven images.
- Pointed the eight documentation pages that embed these images (docs/en/, docs/ar/) at the
  new paths, and updated the manifest `images` list in the same commit.

Written in commits b991501 (move and rename) and 9058702 (the Screenshots section in
static/description/index.html). The repository was scanned again on apps.odoo.com at 13:08 EET
and the public page checked visually: the gallery shows the three original screenshots and the
description shows the four new ones, seven images in total on
https://apps.odoo.com/apps/modules/19.0/whats360_order_alerts

### Still open

- Account address still the default "Charlotte, United States"; changing it to Egypt needs the
  real business address fields (phone, city, street, zip).
- Cover image: the manifest `images` order was changed in commit a593711 so that
  `main_screenshot.png` (the lead form with the WhatsApp counter) is the store cover. The
  repository was scanned again at 12:46 EET and the public page now shows that screenshot first.

### Secrets map

| Secret | Where it lives | Notes |
| --- | --- | --- |
| Odoo account password | Vault entry "Odoo — Whats360 (info@whats360.live)", sites odoo.com | Generated by the vault, never written to a file or a message |
| Whats360 API token and instance id | Vault entry "Whats360 API token (whats360user)" | Copied to a 0600 file for the test, read inside the command, file deleted after |
| GitHub credentials for whats360-api | Vault entry "GitHub whats360-api token (Contents read+write)" | Used through a temporary credential helper, never stored in .git/config |
| Demo token in the local test database | value `demo-token-2f7c1a9e`, fake, local only | Not a real token |
