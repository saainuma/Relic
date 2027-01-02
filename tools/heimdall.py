# passwords

import secrets
import string


def generate (length: int = 16) -> str :
    if length < 8:
        raise ValueError("password too short")
    alf: str  = string.ascii_letters + string.punctuation + string.digits
    return''.join(secrets.choice(alf)for _ in range (length))
