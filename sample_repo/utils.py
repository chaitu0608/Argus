"""Generic string and formatting helpers."""


def slugify(text: str) -> str:
    """Turn a title into a URL-friendly slug."""
    return "-".join(text.lower().split())


def truncate(text: str, max_len: int = 80) -> str:
    """Shorten text with an ellipsis if it exceeds max_len."""
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."


def normalize_email(email: str) -> str:
    """Lowercase and strip whitespace from an email address."""
    return email.strip().lower()
