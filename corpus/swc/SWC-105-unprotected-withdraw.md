# SWC-105 — Unprotected Ether Withdrawal

**CWE:** CWE-284 Improper Access Control

## Description

A withdraw or sweep function is callable by anyone, or only weakly gated (`tx.origin`, missing `onlyOwner`, public `selfdestruct` leftover).

## What Argus looks for

- `withdraw` / `drain` / `sweep` without `msg.sender` authorization
- Owner functions left `public` after proxy init
- Missing two-step ownership transfer

## Remediation

Restrict privileged functions. Initialize proxies. Avoid `tx.origin` for auth (see SWC-115).
