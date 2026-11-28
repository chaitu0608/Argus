# bZx (2020) — oracle / spot-price manipulation

**Year:** 2020  
**Chain:** Ethereum  
**SWC class:** oracle-price-manipulation  
**Label:** exploited / high_risk

## Root cause

Lending/leverage logic trusted a DEX spot price that could be moved in the same transaction (flash-loan sized). Collateral was valued against a fictional price.

## Agent takeaway

If `assess` sees Uniswap `getReserves` used as an oracle, score caution/high_risk even if Slither is quiet.
