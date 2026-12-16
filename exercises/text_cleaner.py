def clean_text(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    cleaned = " ".join(text.strip().lower().split())
    if cleaned == "":
        raise ValueError("text must not be empty")
    return cleaned