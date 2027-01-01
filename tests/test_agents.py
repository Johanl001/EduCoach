"""Tests for agent modules."""

from agents.planner_agent import build_planner_agent
from agents.tutor_agent import build_tutor_agent
from agents.evaluator_agent import build_evaluator_agent
from agents.scheduler_agent import build_scheduler_agent


def test_planner_agent_generate(model_wrapper, fake_client, monkeypatch):
    monkeypatch.setattr("agents.planner_agent.model", model_wrapper)
    agent = build_planner_agent()
    result = agent.generate("Create a study plan")
    assert result == "fake response"


def test_tutor_agent_generate_response(model_wrapper, fake_client, monkeypatch):
    monkeypatch.setattr("agents.tutor_agent.model", model_wrapper)
    agent = build_tutor_agent()
    result = agent.generate_response("Explain photosynthesis")
    assert result == "fake response"


def test_evaluator_agent_generate_response(model_wrapper, fake_client, monkeypatch):
    monkeypatch.setattr("agents.evaluator_agent.model", model_wrapper)
    agent = build_evaluator_agent()
    result = agent.generate_response("Grade this answer")
    assert result == "fake response"


def test_scheduler_agent_generate_response(model_wrapper, fake_client, monkeypatch):
    monkeypatch.setattr("agents.scheduler_agent.model", model_wrapper)
    agent = build_scheduler_agent()
    result = agent.generate_response("Schedule a session")
    assert result == "fake response"