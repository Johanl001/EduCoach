"""Entry point for running EduCoach locally."""

from agents.planner_agent import build_planner_agent

from config import GOOGLE_API_KEY  # validates the key is present


def main():
    print("Starting EduCoach locally...")
    planner = build_planner_agent()
    print("Planner agent loaded.")

    response = planner.generate("Create a study plan for Python basics.")
    print("\nPlanner Response:\n", response)


if __name__ == "__main__":
    main()