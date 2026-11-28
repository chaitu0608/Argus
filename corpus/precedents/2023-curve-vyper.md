# Curve Vyper compiler bug (2023)

**Year:** 2023  
**Chain:** Ethereum  
**SWC class:** compiler / reentrancy-lock broken  
**Label:** exploited / high_risk

## Root cause

Certain Vyper versions miscompiled reentrancy locks on some pool contracts. Locks that appeared present in source did not protect at runtime. Multiple pools were drained.

## Agent takeaway

Compiler version is part of risk. Source that “looks guarded” is not enough; toolchain bugs exist.
