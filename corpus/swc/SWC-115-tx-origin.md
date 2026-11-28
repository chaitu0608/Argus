# SWC-115 — Authorization through tx.origin

## Description

`tx.origin` is the original EOA. If a victim EOA is phished into calling a malicious contract, that contract can impersonate the user against any contract that auth-checks `tx.origin`.

## What Argus looks for

- `require(tx.origin == owner)`
- Mix of `tx.origin` and `msg.sender` in the same auth path

## Remediation

Authorize with `msg.sender` (or signed session keys / account abstraction), never `tx.origin`.
