# Cream Finance (2021) — reentrancy across lending tokens

**Year:** 2021  
**Chain:** Ethereum  
**SWC class:** SWC-107  
**Label:** exploited / high_risk

## Root cause

A token callback (ERC-777-style) re-entered the lending protocol before collateral accounting settled. Flash liquidity amplified the same reentrancy class as The DAO.

## Agent takeaway

Reentrancy is not only `call.value`. Any external hook before state updates is in-scope.
