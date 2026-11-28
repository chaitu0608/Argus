# Euler (2023) — donation / self-liquidation accounting

**Year:** 2023  
**Chain:** Ethereum  
**SWC class:** (protocol-specific accounting; related to donation attacks)  
**Label:** exploited / high_risk

## Root cause

A donate-to-self / violation of assumed share invariants let an attacker inflate or empty a pool’s internal exchange rate and drain lending liquidity. Audits had not treated this combination as fatal.

## Agent takeaway

Static analysis may miss protocol-invariant bugs. RAG precedent still flags “donation attack / share inflation” as high_risk language.
