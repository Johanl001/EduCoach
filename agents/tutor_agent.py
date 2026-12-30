"""Tutor Agent using Gemini via shared model wrapper."""

from model import model


def build_tutor_agent():
    class Tutor:
        def generate_response(self, prompt: str) -> str:
            return model.generate(prompt)

    return Tutor()