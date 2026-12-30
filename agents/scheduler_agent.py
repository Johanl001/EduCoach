"""Scheduler Agent using Gemini via shared model wrapper."""

from model import model


def build_scheduler_agent():
    class Scheduler:
        def generate_response(self, prompt: str) -> str:
            return model.generate(prompt)

    return Scheduler()