# Nomad bridge (2022) — uninitialized / too-permissive replica

**Year:** 2022  
**Chain:** Ethereum  
**SWC class:** access-control-proxy  
**Label:** exploited / high_risk

## Root cause

A replica/bridge contract treated a zero/uninitialized root as valid, so almost any message looked proven. Many copy-paste transactions followed.

## Agent takeaway

Uninitialized state that means “success” is a classic false-accept. Proxies and bridges need initialize-in-same-tx.
