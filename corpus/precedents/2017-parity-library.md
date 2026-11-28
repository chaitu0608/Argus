# Parity wallet library freeze (2017)

**Year:** 2017  
**Chain:** Ethereum  
**SWC class:** SWC-106, SWC-112  
**Label:** exploited / high_risk

## Root cause

A shared library contract used via `delegatecall` exposed a kill/init path. Once destroyed, many wallets depending on that library could no longer spend. Unprotected `selfdestruct` on a *library* is catastrophic because callers share its code.

## Agent takeaway

Treat any `selfdestruct` and any user-influenced `delegatecall` target as high_risk until proven owner-gated and non-library.
