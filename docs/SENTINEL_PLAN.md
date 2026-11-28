# Argus Sentinel — Working Plan

**Product:** a read-only MCP risk gate. Before an agent wallet signs against an unfamiliar contract, Argus returns a **risk score + cited explanation** from static analysis + RAG over SWC patterns and historical DeFi incident writeups.

**Not:** a swap/send/deploy MCP, a chatbot UI, or an exploit toolkit. No signing, no custody, no PoC payloads.

This document is the locked plan. The original codebase-RAG work stays as the retrieval engine.

---

## Locked decisions

| Decision | Lock |
|---|---|
| Chain | Ethereum mainnet, **read-only**. Base later. |
| Vector DB | **Chroma** (already working). Qdrant only if we outgrow local. |
| Embeddings | `all-MiniLM-L6-v2` (same as Phase 1) |
| Corpus | SWC descriptions + ~15 **high-level** incident writeups. **No DeFiHackLabs PoC code.** |
| Orchestration | Plain Python synthesis first. LangGraph in Phase 3. |
| Postgres / K8s | Skip until eval scale. JSON logs are enough. |
| MCP | Phase 4. Prove CLI assess first. |
| Explorer fetch | Phase 2 (Etherscan verified source). Phase 0 uses a local `.sol` fixture. |

---

## Architecture (what actually runs)

```
assess(address | local .sol)
    ├─ Static: Slither JSON if installed, else a labeled heuristic fallback
    ├─ RAG: embed findings + source summary → Chroma `sentinel` collection
    └─ Synthesis: score 0–100, verdict, cited SWC + precedent paths
```

MCP wraps that same function later. Eval labels live under `eval/`.

---

## Phases

| Phase | Done when | Status |
|---|---|---|
| **0** Setup | `venv`, corpus on disk, sample `.sol`, plan in repo | this pass |
| **1** RAG | `index_corpus` + query *reentrancy in withdraw* hits SWC-107 / DAO writeup | this pass |
| **2** Static | Etherscan verified source → Slither JSON findings | next |
| **3** Synthesis | Combine static + RAG into one scored report (CLI) | stub now, LLM later |
| **4** MCP | `assess_contract_risk` in Claude Code / Desktop | later |
| **5** Eval | 10 labeled contracts, precision/recall on a slide | later |
| **6** Demo | 90s: paste address → findings → citation → score | later |

Hackathon cut: skip Phase 2 explorer fetch; demo local fixture + MCP if time.

---

## MCP schema (target)

`assess_contract_risk(address, chain=ethereum)` →

- `risk_score` 0–100
- `verdict`: `safe` | `caution` | `high_risk`
- `findings`: static findings with tool name
- `precedent`: retrieved writeups with paths + similarity
- `explanation`: plain language an agent can refuse-to-sign on

---

## Eval (Phase 5, not now)

- Exploited set: historical incidents, **labels only** (address + expected `high_risk` + SWC).
- Safe set: well-known audited blue chips (expected `safe` / `caution`, not silent fail).
- Report recall on exploited, false-positive rate on safe. Do not invent percentages before the harness runs.

---

## Safety / legal

- Read-only chain access. Never hold keys.
- Corpus is classification + public incident *root cause*, not attack procedures.
- Approval gate still applies when/if any write demo exists (testnet only).

---

## Commands (Phase 0–1)

```bash
cd /Users/chaitu0608/Desktop/Projects/Argus
source venv/bin/activate
python -m argus.indexer --path ./corpus --collection sentinel
python -m argus.retriever "reentrancy in withdraw function" --collection sentinel
python -m argus.sentinel assess --source samples/reentrancy_bank.sol
```

---

## Next after this pass

1. Install Slither + solc and replace the heuristic fallback on the sample.
2. Etherscan verified-source pull (`ETHERSCAN_API_KEY`).
3. MCP wrapper around `assess()`.
