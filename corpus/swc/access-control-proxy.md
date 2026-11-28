# Access control / uninitialized proxy class

## Description

Proxy contracts whose `initialize` was never called, or `upgradeTo` left open, let a stranger become admin. Nomad-style “uninitialized replica” and several vault takeovers are this class.

## What Argus looks for

- Initializable contracts without `initialized = true`
- `upgradeTo` / `changeAdmin` without owner
- `delegatecall` to a user-supplied logic address

## Remediation

Initialize in the same tx as deploy. Lock implementation. Timelock upgrades.
