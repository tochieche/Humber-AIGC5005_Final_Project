import re


def contact(name, email):
    if not isinstance(name, str) or not isinstance(email, str):
        raise ValueError("Contact details must be text")
    name = " ".join(name.split())
    email = email.strip().lower()
    if (
        not 1 <= len(name) <= 80
        or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email)
        or len(email) > 254
    ):
        raise ValueError("Enter a valid name and email")
    return name, email
