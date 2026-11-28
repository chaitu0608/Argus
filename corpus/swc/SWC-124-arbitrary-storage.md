# SWC-124 — Arbitrary Storage Write

## Description

Unconstrained array or mapping writes can clobber adjacent storage (including owner). Uninitialized storage pointers on old Solidity are in the same family.

## What Argus looks for

- User-controlled indexes into packed structs
- Assembly `sstore` with computed slots
- Uninitialized local struct in very old compilers

## Remediation

Bound indexes. Do not expose raw slot writes. Upgrade compiler.
