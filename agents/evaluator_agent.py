"""Evaluator Agent using Gemini via shared model wrapper."""

from model import model


def build_evaluator_agent():
    class Evaluator:
        def generate_response(self, prompt: str) -> str:
            return model.generate(prompt)

    return Evaluator()