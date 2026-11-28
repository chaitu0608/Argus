# Argus

Pre-transaction **risk gate** for agent wallets: retrieve SWC + historical DeFi incident writeups, run static checks, return a **cited risk score**. Exposed later as MCP. Read-only. No signing, no exploit PoCs.

Working plan: [`docs/SENTINEL_PLAN.md`](docs/SENTINEL_PLAN.md)

## Quick start

```bash
cd /Users/chaitu0608/Desktop/Projects/Argus
source venv/bin/activate

# Index the security corpus (SWC + incident writeups)
python -m argus.indexer --path ./corpus --collection sentinel

# Retrieval smoke test
python -m argus.retriever "reentrancy in withdraw function" --collection sentinel

# Assess the local fixture (heuristic if Slither is not installed)
python -m argus.sentinel --source samples/reentrancy_bank.sol
```

Original code-RAG (Phase 1 learning path) still works:

```bash
python -m argus.indexer --path ./sample_repo --collection codebase
python -m argus.retriever "how do we authenticate a user" --collection codebase
```

## Layout

```
argus/           indexer, retriever, sentinel.assess
corpus/          SWC descriptions + public incident writeups
samples/         local Solidity fixtures (not live contracts)
eval/            labeled set (stub)
docs/            SENTINEL_PLAN.md
```

## Phases

| Phase | Focus |
|-------|--------|
| 0–1 | Corpus RAG (current) |
| 2 | Etherscan verified source + Slither |
| 3 | Stronger synthesis (LLM / LangGraph) |
| 4 | MCP `assess_contract_risk` |
| 5 | Precision/recall on labeled addresses |
| 6 | Demo polish |
