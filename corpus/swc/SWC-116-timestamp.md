# SWC-116 — Block Values as Time

## Description

`block.timestamp` can be skewed within consensus bounds. Using it as the sole unlock clock for large vested amounts is fragile.

## What Argus looks for

- Critical unlocks keyed only to `block.timestamp`
- Interest or option expiry with no oracle/heartbeat

## Remediation

Accept skew, use longer windows, or an agreed time source with bounds checks.
