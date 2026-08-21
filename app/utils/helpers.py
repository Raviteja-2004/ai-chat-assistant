"""Small reusable helpers used across the app."""


def is_blank(text: str) -> bool:
    """True if the text is empty or only whitespace."""
    return not text or not text.strip()


def truncate(text: str, max_length: int) -> str:
    """Cuts text down to max_length characters, for safe logging."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."
