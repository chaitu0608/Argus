"""Index text files into a named Chroma collection."""

from __future__ import annotations

import argparse
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

from argus.config import (
    CODE_COLLECTION,
    DEFAULT_DB_DIR,
    EMBED_MODEL_NAME,
    INDEX_SUFFIXES,
    SKIP_DIRS,
)


def collect_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in INDEX_SUFFIXES:
            continue
        files.append(path)
    return sorted(files)


def chunk_file(path: Path, repo_root: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(repo_root)
    kind = "swc" if "swc" in rel.parts else "precedent" if "precedents" in rel.parts else "file"
    return {
        "id": str(rel).replace("/", "_"),
        "document": text,
        "metadata": {
            "filename": path.name,
            "path": str(rel),
            "kind": kind,
        },
    }


def index_path(source: str, db_dir: str = DEFAULT_DB_DIR, collection_name: str = CODE_COLLECTION) -> int:
    root = Path(source).resolve()
    if not root.is_dir():
        raise SystemExit(f"Not a directory: {root}")

    files = collect_files(root)
    if not files:
        raise SystemExit(f"No indexable files under {root} (suffixes: {sorted(INDEX_SUFFIXES)})")

    chunks = [chunk_file(f, root) for f in files]
    print(f"Found {len(chunks)} file(s) to index under {root}")

    client = chromadb.PersistentClient(path=db_dir)
    try:
        client.delete_collection(collection_name)
    except Exception:
        pass
    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"},
    )

    print(f"Loading embedding model ({EMBED_MODEL_NAME})...")
    model = SentenceTransformer(EMBED_MODEL_NAME)
    documents = [c["document"] for c in chunks]
    embeddings = model.encode(documents, show_progress_bar=True).tolist()

    collection.upsert(
        ids=[c["id"] for c in chunks],
        documents=documents,
        embeddings=embeddings,
        metadatas=[c["metadata"] for c in chunks],
    )

    print(f"Indexed {len(chunks)} chunk(s) into {db_dir}/{collection_name}")
    for c in chunks:
        print(f"  - {c['metadata']['path']}")
    return len(chunks)


def main() -> None:
    parser = argparse.ArgumentParser(description="Index a folder into Chroma")
    parser.add_argument("--path", "--repo", dest="path", required=True, help="Folder to index")
    parser.add_argument("--db", default=DEFAULT_DB_DIR)
    parser.add_argument("--collection", default=CODE_COLLECTION)
    args = parser.parse_args()
    index_path(args.path, args.db, args.collection)


if __name__ == "__main__":
    main()
