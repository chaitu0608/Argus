# SWC-128 — Denial of Service (Gas / Unbounded Loops)

## Description

Unbounded loops over user-grown arrays can hit the block gas limit and freeze withdrawals or settlements.

## What Argus looks for

- `for (i < users.length)` in withdraw/distribute
- Push-only arrays with no pagination

## Remediation

Pull payments, pagination, or caps on list size.
