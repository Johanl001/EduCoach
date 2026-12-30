"""Planner Agent using Gemini via shared model wrapper."""

from model import model


def build_planner_agent():
    """Build the planner agent.

    The model is configured centrally via GEMINI_MODEL env var
    (default: gemini-3.8-flash). No API key is passed here because
    the shared client in model.py handles authentication.
    """

    class Planner:
        def generate(self, prompt: str) -> str:
            return model.generate(prompt)

    return Planner()