# SWC-107 — Reentrancy

**CWE:** CWE-841 Improper Enforcement of Behavioral Workflow

## Description

An external call can re-enter the calling contract before the first invocation finishes. If balances or allowances are updated *after* the call, a second entry can drain funds using stale state.

## What Argus looks for

- Ether or token transfer (`call`, `transfer`, `send`, or ERC-20 `transfer`) before updating the accounting mapping
- Missing reentrancy guard on withdraw / claim / settle paths
- Checks-Effects-Interactions violated on payable functions

## Remediation

- Checks-Effects-Interactions: update state, then interact
- Mutex / OpenZeppelin `ReentrancyGuard`
- Pull-over-push payments where possible

## Related incidents

The DAO (2016). Cream and other lending-pool drains that reused the same control-flow bug class.
