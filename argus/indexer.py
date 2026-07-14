"""
Phase 1 indexer — walk a repo, chunk files, embed, store in Chroma.

Pipeline (naive, on purpose):
  1. Walk the repo for .py files
  2. One chunk = entire file contents  (AST per-function comes later)
  3. Embed each chunk with all-MiniLM-L6-v2  →  vector of 384 floats
  4. Upsert into a local Chroma collection with metadata {filename, path}
"""

from __future__ import annotations

import argparse
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# Same model must be used in retriever.py — embeddings are only comparable
# if produced by the same model in the same way.
EMBED_MODEL_NAME = "all-MiniLM-L6-v2"
DEFAULT_DB_DIR = "./chroma_db"
COLLECTION_NAME = "codebase"


def collect_python_files(repo_path: Path) -> list[Path]:
    """Return every .py file under repo_path, skipping common junk dirs."""
    skip = {".git", "venv", "__pycache__", "node_modules", ".venv"}
    files: list[Path] = []
    for path in repo_path.rglob("*.py"):
        if any(part in skip for part in path.parts):
            continue
        files.append(path)
    return sorted(files)


def chunk_file(path: Path, repo_root: Path) -> dict:
    """
    Naive chunking: whole file → one chunk.

    Why metadata? So when retrieval returns a chunk, we can point
    back to the real file instead of dumping anonymous text.
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(repo_root)
    return {
        "id": str(rel).replace("/", "_"),
        "document": text,
        "metadata": {
            "filename": path.name,
            "path": str(rel),
        },
    }


def index_repo(repo_path: str, db_dir: str = DEFAULT_DB_DIR) -> int:
    root = Path(repo_path).resolve()
    if not root.is_dir():
        raise SystemExit(f"Not a directory: {root}")

    files = collect_python_files(root)
    if not files:
        raise SystemExit(f"No .py files found under {root}")

    chunks = [chunk_file(f, root) for f in files]
    print(f"Found {len(chunks)} file(s) to index under {root}")

    # PersistentClient writes to disk so retriever.py can open the same DB later.
    client = chromadb.PersistentClient(path=db_dir)

    # Drop + recreate so re-indexing a repo doesn't leave stale chunks.
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},  # cosine = angle-based closeness
    )

    print(f"Loading embedding model ({EMBED_MODEL_NAME})...")
    model = SentenceTransformer(EMBED_MODEL_NAME)

    documents = [c["document"] for c in chunks]
    # encode() → numpy array of shape (n_chunks, 384)
    embeddings = model.encode(documents, show_progress_bar=True).tolist()

    collection.upsert(
        ids=[c["id"] for c in chunks],
        documents=documents,
        embeddings=embeddings,
        metadatas=[c["metadata"] for c in chunks],
    )

    print(f"Indexed {len(chunks)} chunk(s) into {db_dir}/{COLLECTION_NAME}")
    for c in chunks:
        print(f"  - {c['metadata']['path']}")
    return len(chunks)


def main() -> None:
    parser = argparse.ArgumentParser(description="Index a repo into Chroma for Argus RAG")
    parser.add_argument("--repo", required=True, help="Path to the code repo to index")
    parser.add_argument("--db", default=DEFAULT_DB_DIR, help="Chroma persistence directory")
    args = parser.parse_args()
    index_repo(args.repo, args.db)


if __name__ == "__main__":
    main()
