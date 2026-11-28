# The DAO (2016) — reentrancy drain

**Year:** 2016  
**Chain:** Ethereum  
**SWC class:** SWC-107  
**Label for eval:** exploited / high_risk

## Root cause (public, high level)

A split/withdraw path sent ether to the caller **before** updating the internal credit. A malicious callee could re-enter `withdraw` and drain while the mapping still showed a full balance. This is the canonical Checks-Effects-Interactions failure.

## Why an agent wallet should care

Any “vault withdraws then books the debit” pattern is the same class, even in 2026 Solidity, if a callback (ERC-777, hooks, `call`) happens first.

## Sources

- Ethereum Foundation / historical post-mortems of The DAO
- SWC-107 registry description
