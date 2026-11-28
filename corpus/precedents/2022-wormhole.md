# Wormhole (2022) — signature / guardian verification skip

**Year:** 2022  
**Chain:** Solana + Ethereum bridge  
**SWC class:** access-control (verify skipped)  
**Label:** exploited / high_risk

## Root cause

Bridge minting trusted a verification path that could be made to accept a forged message (sysvar / signature check bypass on the Solana program side). Unlocks on Ethereum followed.

## Agent takeaway

Cross-chain “mint if attested” contracts are high-impact. If source is unverified or verify logic is thin, verdict should not be `safe`.
