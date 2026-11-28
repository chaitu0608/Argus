"""Retrieve nearest chunks from a named Chroma collection."""

from __future__ import annotations

import argparse

import chromadb
from sentence_transformers import SentenceTransformer

from argus.config import CODE_COLLECTION, DEFAULT_DB_DIR, EMBED_MODEL_NAME, SENTINEL_COLLECTION


def retrieve(
    query: str,
    db_dir: str = DEFAULT_DB_DIR,
    n_results: int = 5,
    collection_name: str = CODE_COLLECTION,
) -> list[dict]:
    client = chromadb.PersistentClient(path=db_dir)
    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"},
    )

    count = collection.count()
    if count == 0:
        hint = (
            f"python -m argus.indexer --path ./corpus --collection {SENTINEL_COLLECTION}"
            if collection_name == SENTINEL_COLLECTION
            else "python -m argus.indexer --path ./sample_repo --collection codebase"
        )
        raise SystemExit(f"Collection '{collection_name}' is empty. Run: {hint}")

    n_results = min(n_results, count)
    model = SentenceTransformer(EMBED_MODEL_NAME)
    query_embedding = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results,
        include=["documents", "metadatas", "distances"],
    )

    hits: list[dict] = []
    for i in range(len(results["ids"][0])):
        distance = results["distances"][0][i]
        meta = results["metadatas"][0][i] or {}
        hits.append(
            {
                "id": results["ids"][0][i],
                "path": meta.get("path"),
                "filename": meta.get("filename"),
                "kind": meta.get("kind"),
                "distance": distance,
                "similarity": 1.0 - distance,
                "document": results["documents"][0][i],
            }
        )
    return hits


def main() -> None:
    parser = argparse.ArgumentParser(description="Retrieve chunks for a query")
    parser.add_argument("query", nargs="+")
    parser.add_argument("--db", default=DEFAULT_DB_DIR)
    parser.add_argument("-n", type=int, default=5)
    parser.add_argument("--collection", default=CODE_COLLECTION)
    args = parser.parse_args()

    query = " ".join(args.query)
    print(f"Query: {query}\n")
    hits = retrieve(query, db_dir=args.db, n_results=args.n, collection_name=args.collection)
    for rank, hit in enumerate(hits, start=1):
        kind = hit.get("kind") or ""
        print(f"--- #{rank}  {hit['path']}  {kind}  (similarity={hit['similarity']:.3f}) ---")
        preview = (hit["document"] or "").strip().splitlines()
        for line in preview[:12]:
            print(line)
        if len(preview) > 12:
            print("  ...")
        print()


if __name__ == "__main__":
    main()
