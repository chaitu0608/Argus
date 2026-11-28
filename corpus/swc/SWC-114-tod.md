# SWC-114 — Transaction Order Dependence

## Description

Visible mempool transactions can be front-run. Approvals, oracle updates, and AMM swaps are classic TOD / sandwich surfaces.

## What Argus looks for

- ERC-20 `approve` race (use increase/decrease or permit)
- Slippage / deadline missing on DEX-like functions
- Governance actions executable in the same block as a flash loan

## Remediation

Deadlines, min-out, commit-reveal, or private orderflow where appropriate.
