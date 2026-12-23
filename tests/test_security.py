import pytest
from fastapi import HTTPException

from app.core import security

def test_valid_api_key(monkeypatch):
    monkeypatch.setattr(security.settings, "api_key", "test-secret")

    result = security.require_api_key("test-secret")

    assert result is None

def test_missing_api_key(monkeypatch):
    monkeypatch.setattr(security.settings, "api_key", "test-secret")

    with pytest.raises(HTTPException) as exc_info:
        security.require_api_key(None)

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Invalid or missing API key"

def test_invalid_api_key(monkeypatch):
    monkeypatch.setattr(security.settings, "api_key", "test-secret")

    with pytest.raises(HTTPException) as exc_info:
        security.require_api_key("wrong-secret")

    assert exc_info.value.status_code == 401
