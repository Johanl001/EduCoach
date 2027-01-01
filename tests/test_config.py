"""Tests for the settings module (F25)."""

import os
import importlib

import config


def test_config_loads_with_api_key(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key-123")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-3.8-flash")
    importlib.reload(config)
    assert config.GOOGLE_API_KEY == "test-key-123"
    assert config.GEMINI_MODEL == "gemini-3.8-flash"


def test_config_defaults_model(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key-123")
    monkeypatch.delenv("GEMINI_MODEL", raising=False)
    importlib.reload(config)
    assert config.GEMINI_MODEL == "gemini-3.8-flash"


def test_config_raises_without_api_key(monkeypatch):
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    with open(".env", "w") as f:
        f.write("")
    try:
        importlib.reload(config)
    except RuntimeError:
        pass
    else:
        raise AssertionError("Expected RuntimeError for missing API key")
    finally:
        if os.path.exists(".env"):
            os.remove(".env")