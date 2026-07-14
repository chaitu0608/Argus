"""
Phase 1 retriever — embed a natural-language query, find nearest code chunks.

Retrieval loop:
  1. Open the same Chroma DB the indexer wrote
  2. Embed the query with the SAME model (all-MiniLM-L6-v2)
  3. Ask Chroma for the top-k nearest vectors (cosine distance)
  4. Print path + score + snippet so you can judge if it got the right file
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# Must match indexer.py exactly.
EMBED_MODEL_NAME = "all-MiniLM-L6-v2"
DEFAULT_DB_DIR = "./chroma_db"
COLLECTION_NAME = "codebase"


def retrieve(query: str, db_dir: str = DEFAULT_DB_DIR, n_results: int = 5) -> list[dict]:
    client = chromadb.PersistentClient(path=db_dir)
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    count = collection.count()
    if count == 0:
        raise SystemExit(
            f"Collection '{COLLECTION_NAME}' is empty. "
            "Run: python -m argus.indexer --repo ./sample_repo"
        )

    n_results = min(n_results, count)

    model = SentenceTransformer(EMBED_MODEL_NAME)
    # Same shape as a single chunk embedding: list of 384 floats
    query_embedding = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results,
        include=["documents", "metadatas", "distances"],
    )

    hits: list[dict] = []
    for i in range(len(results["ids"][0])):
        # Chroma returns distance (lower = closer). For cosine space,
        # similarity ≈ 1 - distance. Handy for human-readable scores.
        distance = results["distances"][0][i]
        hits.append(
            {
                "id": results["ids"][0][i],
                "path": results["metadatas"][0][i].get("path"),
                "filename": results["metadatas"][0][i].get("filename"),
                "distance": distance,
                "similarity": 1.0 - distance,
                "document": results["documents"][0][i],
            }
        )
    return hits


def main() -> None:
    parser = argparse.ArgumentParser(description="Retrieve code chunks for a query")
    parser.add_argument("query", nargs="+", help="Natural language question about the code")
    parser.add_argument("--db", default=DEFAULT_DB_DIR, help="Chroma persistence directory")
    parser.add_argument("-n", type=int, default=5, help="Number of results")
    args = parser.parse_args()

    query = " ".join(args.query)
    print(f"Query: {query}\n")

    hits = retrieve(query, db_dir=args.db, n_results=args.n)
    for rank, hit in enumerate(hits, start=1):
        print(f"--- #{rank}  {hit['path']}  (similarity={hit['similarity']:.3f}) ---")
        # Show a short preview so you can eyeball whether it's the right code
        preview = hit["document"].strip().splitlines()
        for line in preview[:12]:
            print(line)
        if len(preview) > 12:
            print("  ...")
        print()


if __name__ == "__main__":
    main()
