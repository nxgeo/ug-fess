def authenticate(username: str, password: str) -> bool:
    return bool(username.strip() and password.strip())
