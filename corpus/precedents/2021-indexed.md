# Indexed Finance / similar AMM index (2021) — undercollateralized pool math

**Year:** 2021  
**Chain:** Ethereum  
**SWC class:** oracle-price-manipulation / pool math  
**Label:** exploited / high_risk

## Root cause

Index/AMM designs that assume balanced pool prices can be pushed off peg in one transaction, then minted or redeemed at a false index price.

## Agent takeaway

Custom pool math without a robust external price is in the Harvest/bZx family.
