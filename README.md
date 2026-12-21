# ADNANI V2Ray Config

Independent subscription refresh workflow for validated V2Ray-compatible links.

## Subscription output

The repository publishes its generated output at:

`https://raw.githubusercontent.com/adnani1992/v2ray-config/main/config_file.txt`

Do not use the working-branch artifact as a production subscription. The main-branch URL is only valid after the reviewed pull request is merged and a successful refresh has produced a client-tested file.

## Configure an authorized source

Before any refresh, an owner must set the repository Actions variable:

- `V2RAY_SOURCE_URL`: HTTPS URL of a source the owner is authorized to retrieve and redistribute.
- `V2RAY_MIN_ITEMS`: optional minimum number of unique entries (default 5).

There is deliberately no built-in third-party source. The previously referenced public source has no declared repository license, so it is not configured as a default and its contents must not be republished without permission.

## Refresh and safety behavior

- GitHub Actions validates the Python generator on pull requests.
- A scheduled workflow is configured for every 10 minutes. GitHub schedules run only from the default branch and can be delayed; check the Actions run history before relying on freshness.
- The generator checks HTTP success, response size, UTF-8, supported URI schemes, duplicate entries, and a minimum unique-entry count.
- Output is replaced atomically only after validation. A failed or undersized fetch preserves the previous file.
- The refresh job does not run on pull requests.

## Security and privacy

Never commit private subscription URLs, access tokens, UUIDs, passwords, or personal credentials. Do not treat public proxy links as private or trusted. Validate the output in a disposable client before moving any live device to it.
