# Poly Network (2021) — privileged keeper / access control

**Year:** 2021  
**Chain:** multi-chain  
**SWC class:** SWC-105 / access-control-proxy  
**Label:** exploited / high_risk

## Root cause

A privileged role that could change keepers or vault owners was reachable in a way that let an attacker replace the intended admin. Not a novel opcode bug — authorization design.

## Agent takeaway

Unprotected `changeOwner` / `setKeeper` / `upgradeTo` is as dangerous as reentrancy.
