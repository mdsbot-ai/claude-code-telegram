"""Pytest configuration and fixtures."""

import pytest


@pytest.fixture(autouse=True)
def canonical_persona_workspace(tmp_path, monkeypatch):
    """Provide canonical persona sources for every Settings-backed test."""
    persona_dir = tmp_path / "agents" / "claude" / "standalone-telegram"
    persona_dir.mkdir(parents=True)
    (persona_dir / "SOUL.md").write_text("TEST SOUL", encoding="utf-8")
    (persona_dir / "IDENTITY.md").write_text("TEST IDENTITY", encoding="utf-8")
    monkeypatch.setenv("PERSONA_WORKSPACE_ROOT", str(tmp_path))


@pytest.fixture
def sample_user_id():
    """Sample Telegram user ID for testing."""
    return 123456789


@pytest.fixture
def sample_config():
    """Sample configuration for testing."""
    return {
        "telegram_bot_token": "test_token",
        "telegram_bot_username": "test_bot",
        "approved_directory": "/tmp/test_projects",
        "persona_workspace_root": "/tmp/test_projects",
        "allowed_users": [123456789],
    }
