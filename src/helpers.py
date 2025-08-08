import random

def valid_email():
    return f"user{random.randint(100000, 999999)}@example.com"

def invalid_email():
    return f"user{random.randint(100000, 999999)}@example"

def password():
    return str(random.randint(100000, 999999))