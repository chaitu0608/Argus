# Oracle / price-manipulation class (not a single SWC)

## Description

Spot DEX prices, a single Uniswap pool, or a poorly lagged TWAP can be moved inside one transaction (often with a flash loan). Protocols that treat that spot as “fair value” mint, liquidate, or borrow against fiction.

## What Argus looks for

- `getAmountsOut` / pair `getReserves` used as a price oracle
- No TWAP, no chainlink, no manipulation-resistant feed
- Borrow/mint against the same pool being traded in-tx

## Remediation

Manipulation-resistant oracles, TWAP with sufficient window, circuit breakers on sudden moves.
