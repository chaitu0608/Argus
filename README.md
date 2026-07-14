# Argus

RAG + agentic MCP server that understands a codebase and can act on it.

**Phase 1 (current):** chunk → embed → store in Chroma → retrieve by natural-language query.

## Quick start

```bash
cd /Users/chaitu0608/Desktop/Projects/Argus
source venv/bin/activate

# Index the sample repo (3 tiny Python files)
python -m argus.indexer --repo ./sample_repo

# Semantic retrieval — this query has almost no word overlap with login()
python -m argus.retriever "how do we authenticate a user"
```

## Layout

```
argus/           # package (indexer, retriever; MCP/agent later)
sample_repo/     # tiny fixture for Phase 1 tests
eval/            # golden-question scripts (Phase 5)
scripts/         # CLI helpers
tests/
```

## Phases

| Phase | Focus |
|-------|--------|
| 1 | RAG core (you are here) |
| 2 | MCP server wrapper |
| 3 | Agent loop |
| 4 | GitHub action tools |
| 5 | Eval + demo |
