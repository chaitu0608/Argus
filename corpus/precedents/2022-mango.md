# Mango Markets (2022) — oracle / perpetual manipulation

**Year:** 2022  
**Chain:** Solana  
**SWC class:** oracle-price-manipulation  
**Label:** exploited / high_risk

## Root cause

Thin oracle / mark price for a perpetual could be pushed so borrowed value exceeded real collateral. Same economic class as bZx, different chain.

## Agent takeaway

Illiquid oracles + borrow is high_risk regardless of EVM vs Solana.
