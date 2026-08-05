def login(user, password):
    if not user or not password:
        return False
    if len(password) < 8:
        return False
    return True
