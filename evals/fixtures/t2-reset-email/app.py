"""Tiny user service."""
import os
import secrets

USERS = {"ana@example.com": {"name": "Ana"}}
RESET_TOKENS = {}


def create_reset_token(email: str) -> str:
    if email not in USERS:
        raise KeyError(email)
    token = secrets.token_urlsafe(32)
    RESET_TOKENS[token] = email
    return token


BASE_URL = os.environ.get("BASE_URL", "http://localhost:8000")
