# Compound (2019) — DAI liquidation / oracle incident (public post-mortems)

**Year:** 2019+  
**Chain:** Ethereum  
**SWC class:** oracle  
**Label:** caution (known protocol; oracle path still material)

## Root cause

Money markets depend on price feeds. Historical DAI/USDC open-price incidents showed liquidations can cascade when the feed is wrong — not always a “hack,” still a risk for an agent sending size.

## Agent takeaway

Blue-chip is not `safe` by brand. Oracle dependency stays in the explanation.
