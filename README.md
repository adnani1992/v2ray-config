# ADNANI V2Ray Config

Independent subscription refresh workflow for validated public V2Ray-compatible links.

## Subscription
Use this repository's own artifact:

`https://raw.githubusercontent.com/adnani1992/v2ray-config/work/independent-audit-2026-12-21/config_file.txt`

The working branch is for testing only. Do not switch production clients to this URL until the workflow has completed successfully and the generated file has been tested in a client.

## Refresh behavior
- GitHub Actions is configured for a 10-minute schedule and manual dispatch.
- The generator downloads the configured source, checks HTTP success, UTF-8 validity, supported URI schemes, deduplicates entries, and enforces a minimum number of valid entries.
- It writes atomically. Failed or undersized downloads do not overwrite the last known-good file.
- The default source is the currently configured public source. Set the repository variable `V2RAY_SOURCE_URL` to change it.
- Optional repository variable `V2RAY_MIN_ITEMS` controls the minimum accepted number of unique entries (default 5).

## Important
GitHub scheduled workflows can be delayed or disabled by GitHub inactivity policies. Check Actions run history before relying on a strict refresh interval. Never add private subscription URLs, tokens, UUIDs, or passwords to committed files.
