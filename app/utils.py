"""Small helpers."""


def clean_title(title: str) -> str:
    return " ".join(title.split())[:120]
