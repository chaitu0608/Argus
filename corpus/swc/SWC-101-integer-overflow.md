# SWC-101 — Integer Overflow and Underflow

**CWE:** CWE-190

## Description

Unchecked arithmetic in Solidity <0.8 can wrap. Inflated balances, underpaid withdrawals, or broken invariants follow. Solidity 0.8+ reverts on overflow by default; `unchecked` blocks restore the old behavior.

## What Argus looks for

- Pragma below 0.8.0 with arithmetic on balances
- `unchecked` around value transfers or share math
- Custom accounting that assumes wrap-around is impossible

## Remediation

Use 0.8+ without `unchecked` on financial math, or SafeMath on older compilers.
