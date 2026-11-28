# SWC-106 — Unprotected SELFDESTRUCT

## Description

`selfdestruct` (or obsolete `suicide`) reachable without strict authorization can freeze funds in dependents or wipe a library used via `delegatecall` (Parity 2017 class).

## What Argus looks for

- `selfdestruct` in implementation or library code
- Kill switches callable by any address
- Libraries used as wallets via `delegatecall`

## Remediation

Avoid `selfdestruct`. If a kill switch exists, hard-gate it and never put it on a shared library.
