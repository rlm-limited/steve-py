# CHANGELOG

<!-- version list -->

## v0.5.1 (2026-12-02)

### Features

- Numbered pages for transactions: `TransactionQuery.max_id` pins a page set so
  pages do not shift while new transactions arrive; `TransactionPage.newest_id`
  and `TransactionPage.newer` report the newest id and how many arrived since.
  Computed in the same COUNT query.


## v0.5.0 (2026-12-01)

### Features

- `steve_db`: read-only access to SteVe's database (chargers, connector status,
  heartbeats, transactions, latest readings, transaction metrics, health), over a
  read-only connection. Install with the `db` extra.
- `steve_sdk.SteveSDK`: one entry point per SteVe install; reads from the
  database, commands (remote stop) through the REST API.
- ([`c3406ef`](https://github.com/rlm-limited/steve-py/commit/c3406ef))

## v0.4.1 (2026-03-26)

### Bug Fixes

- Normalizes the incoming conector status values
  ([`c29f3cf`](https://github.com/rlm-limited/steve-py/commit/c29f3cfd2fc94ce4bae48ff7f49e07f28f766b37))


## v0.4.0 (2026-03-06)

### Bug Fixes

- Re apply fix on transaction stop event factor
  ([`0d854cb`](https://github.com/rlm-limited/steve-py/commit/0d854cb5da82ac72d1fcba0ef32a2d209a1d218e))

- Restore .gitinore file after generation
  ([`e3678e0`](https://github.com/rlm-limited/steve-py/commit/e3678e08051247cbf43896d95233e5aa2394d4c2))

- UNSET expirydate on OCPP Tag form
  ([`1f223cf`](https://github.com/rlm-limited/steve-py/commit/1f223cf0d848199376d0e260ed96a8569edf3724))

### Features

- Add getConnector integrated openapi json file
  ([`788faf2`](https://github.com/rlm-limited/steve-py/commit/788faf29d8e9d74bab97f640792dfde01debf48a))

- Add gitattributes
  ([`91b683b`](https://github.com/rlm-limited/steve-py/commit/91b683b112e0a41eac487619d9ab1f62ab8fcbd2))

- Add package name in open api config file
  ([`cc6d1ad`](https://github.com/rlm-limited/steve-py/commit/cc6d1ad5252b835f91190a8bc4a74fc0f5266390))

- GetCOnnectorStatus with test cases
  ([`1378366`](https://github.com/rlm-limited/steve-py/commit/1378366d91a404c6ed28d91fe1865e79556b362a))


## v0.3.0 (2026-03-06)

### Bug Fixes

- Add dotenv to get credentails from environment file
  ([`5e66ccb`](https://github.com/rlm-limited/steve-py/commit/5e66ccbc507c7d0f8bc75f2498d0bce5f0cd0d60))

- Adjust readme to code naming
  ([`7854861`](https://github.com/rlm-limited/steve-py/commit/785486193fa40bf38b3ffab7a93b25a7545b0326))

- Allow empty expiry date on occp tag forms
  ([`363be77`](https://github.com/rlm-limited/steve-py/commit/363be77d4e85e1798afcb6d7facf774bcb2b10a8))

- Allow transaction stop event factor to be unset
  ([`4441a09`](https://github.com/rlm-limited/steve-py/commit/4441a09f81595cef2b0c51a0e9746f53a476de1f))

### Features

- Add build system for local editable install
  ([`b5ae4ff`](https://github.com/rlm-limited/steve-py/commit/b5ae4ff74ce3edfe5754215ca90d371c9398e7a3))

- Add test transactions test file
  ([`03a29f3`](https://github.com/rlm-limited/steve-py/commit/03a29f3c8a5b707af6857314b9c4d50983a37791))

- Test ocpp tags api endpoints
  ([`799e12f`](https://github.com/rlm-limited/steve-py/commit/799e12f9853d8c0cf9b8be4f09d9638c4e5cc9e2))


## v0.2.0 (2026-03-04)

### Bug Fixes

- Fix openapi definition files
  ([`81ad43c`](https://github.com/rlm-limited/steve-py/commit/81ad43c55a251d8eb1545fe80c5314a394434214))

### Features

- Add steve_mp openapi json file
  ([`ca7abc7`](https://github.com/rlm-limited/steve-py/commit/ca7abc7392569f714c3639c0485c3c3a9f0b2db6))

- Generate python sdk for steve mp
  ([`2ee9fa2`](https://github.com/rlm-limited/steve-py/commit/2ee9fa2c02ad7fda22f53b81b33a82a88a1ab548))


## v0.1.1 (2026-02-27)

### Bug Fixes

- Lint error in readme
  ([`a6bce3b`](https://github.com/rlm-limited/steve-py/commit/a6bce3b8a7208427ab2547cec15969c3d1502f18))

- Update uv lock file
  ([`c8319d3`](https://github.com/rlm-limited/steve-py/commit/c8319d395cffa65cbf857ddb20a0bf5a94359f2a))

### Features

- Add github ci/cd
  ([`c04ae85`](https://github.com/rlm-limited/steve-py/commit/c04ae8540bfde5228b7c8e2c28286eed5c19b41a))


## v0.1.0 (2026-02-26)

- Initial Release
