"""Tests for the model wrapper (F18)."""

import model


def test_model_generate_returns_response(model_wrapper, fake_client):
    result = model_wrapper.generate("Hello")
    assert result == "fake response"
    fake_client.models.generate_content.assert_called_once()


def test_model_falls_back_on_api_error(model_wrapper, fake_client):
    fake_client.models.generate_content.side_effect = Exception("boom")
    result = model_wrapper.generate("Hello")
    assert result == model.FALLBACK_MESSAGE