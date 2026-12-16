#!/bin/sh
# Refuse a personal phone number in the staged files or in a file name.
# The banned list comes from the environment (BANNED_NUMBERS, one per line) or
# from a file named by PII_BANNED_FILE. It is never stored in this repository.
set -u
LIST="${PII_BANNED_FILE:-}"
NUMBERS=""
if [ -n "${BANNED_NUMBERS:-}" ]; then
    NUMBERS="$BANNED_NUMBERS"
elif [ -n "$LIST" ] && [ -f "$LIST" ]; then
    NUMBERS="$(cat "$LIST")"
else
    echo "pii-guard: no banned list configured (BANNED_NUMBERS or PII_BANNED_FILE), nothing to check."
    exit 0
fi
printf '%s\n' "$NUMBERS" | while IFS= read -r raw; do
    n="$(printf '%s' "$raw" | tr -cd '0-9')"
    [ -z "$n" ] && continue
    if git diff --cached --name-only -z | xargs -0 -r grep -IlF -e "$n" 2>/dev/null | grep -q . ; then
        echo "pii-guard: a banned personal number is in the staged files. Commit refused." >&2
        exit 1
    fi
    if git diff --cached --name-only | grep -q "$n" ; then
        echo "pii-guard: a banned personal number is in a staged file name. Commit refused." >&2
        exit 1
    fi
done
