# SWC-104 — Unchecked Call Return Value

## Description

Low-level `call` returns `(bool success, bytes memory data)`. Ignoring `success` means a failed send still looks like a completed withdrawal.

## What Argus looks for

- `.call{value:...}("")` without checking the boolean
- Empty revert data swallowed in try/catch

## Remediation

Check return values or use `transfer`/`safeTransfer` helpers that revert on failure.
