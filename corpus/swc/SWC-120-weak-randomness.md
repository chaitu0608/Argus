# SWC-120 — Weak On-Chain Randomness

## Description

`block.timestamp`, `blockhash`, or `block.difficulty` are miner/validator influenced. Using them as lottery or NFT randomness is predictable or biasable.

## What Argus looks for

- RNG derived only from block attributes
- Commit-reveal missing or with short reveal windows

## Remediation

VRF or off-chain attested randomness; never raw block values for high-value outcomes.
