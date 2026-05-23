from __future__ import annotations

import secrets


def generate_gsi_token() -> str:
    return secrets.token_urlsafe(32)


def validate_gsi_token(payload: dict, expected_token: str) -> bool:
    if not expected_token:
        return True

    auth = payload.get("auth")
    if not isinstance(auth, dict):
        return False

    return auth.get("token") == expected_token

