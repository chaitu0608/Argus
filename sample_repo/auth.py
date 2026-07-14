"""Authentication helpers for the sample app."""


def login(username: str, password: str) -> bool:
    """Verify credentials and start a session for an authenticated user."""
    if not username or not password:
        return False
    # In a real app this would check a password hash against the DB
    return username == "admin" and password == "secret"


def logout(session_id: str) -> None:
    """End the current user session."""
    print(f"Cleared session {session_id}")


def require_auth(session_id: str | None) -> bool:
    """Return True if the caller is currently authenticated."""
    return session_id is not None and len(session_id) > 0
