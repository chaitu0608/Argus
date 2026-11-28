# SWC-112 — Delegatecall to Untrusted Callee

## Description

`delegatecall` runs callee code in the caller’s storage context. An attacker-controlled target can overwrite owner, balances, or implementation slots.

## What Argus looks for

- `delegatecall` with user-supplied address
- Uninitialized proxy implementation / logic slot
- Upgrade functions without access control or timelock

## Remediation

Hardcode trusted implementations. Initialize proxies. Guard upgrades.
