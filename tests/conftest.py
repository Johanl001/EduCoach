"""Pytest fixtures including a fake model client (F22)."""

from unittest.mock import MagicMock

import pytest

from model import ModelWrapper


@pytest.fixture
def fake_client():
    """Fake GenAI client that returns canned responses."""
    client = MagicMock()
    client.models.generate_content.return_value.text = "fake response"
    return client


@pytest.fixture
def model_wrapper(fake_client):
    """ModelWrapper backed by the fake client."""
    return ModelWrapper(client=fake_client, max_retries=1, retry_delay=0)