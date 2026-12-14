def clean(value):
    if not isinstance(value, str):
        raise ValueError("Message must be text")
    value = " ".join(value.split())
    if not 1 <= len(value) <= 500:
        raise ValueError("Message must contain 1–500 characters")
    return value
