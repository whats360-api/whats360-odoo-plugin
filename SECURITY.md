# Security and privacy rules for this repository

Personal phone numbers are never allowed in this repository. A push containing a banned number
fails the pii-guard check, and a local pre-commit hook blocks the commit before it is created.

Business number: +201030741766.

The banned list lives in the repository secret `BANNED_NUMBERS` (one number per line), never in
the code, never in a workflow file, never in a commit message.

API tokens, keys and cookies are never committed either. The Whats360 token and instance id are
entered by each merchant in Odoo and stored in the database parameter `whats360.token`; the
GitHub token used to push this repository lives in the password manager.

If a secret or a personal number reaches the history, do not patch the file: report it, then
rebuild the repository history so the old commits are gone.
