"""Database connection and query helpers."""


def connect(url: str) -> dict:
    """Open a connection to the database."""
    return {"url": url, "open": True}


def fetch_user(conn: dict, user_id: int) -> dict | None:
    """Load a user row by primary key."""
    if not conn.get("open"):
        raise RuntimeError("database connection is closed")
    # Stubbed row for the sample repo
    return {"id": user_id, "name": "demo"}


def execute(conn: dict, sql: str, params: list | None = None) -> int:
    """Run a write query and return rows affected."""
    params = params or []
    print(f"Executing: {sql} with {params}")
    return 1
