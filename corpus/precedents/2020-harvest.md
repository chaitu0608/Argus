# Harvest Finance (2020) — flash loan + Curve virtual price

**Year:** 2020  
**Chain:** Ethereum  
**SWC class:** oracle-price-manipulation  
**Label:** exploited / high_risk

## Root cause

Vault share price used a Curve pool’s virtual price / balances that an in-transaction swap could distort. Deposit and withdraw in one tx extracted value.

## Agent takeaway

Same family as bZx: do not treat AMM internals as a manipulation-resistant oracle.
