def transcript(value):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= 500:
        raise ValueError("Caller transcript must contain 1–500 characters")
    return " ".join(value.split())
