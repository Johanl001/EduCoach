import os
from dotenv import load_dotenv

from agents.planner_agent import build_planner_agent

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key or api_key == "YOUR_KEY_HERE":
    raise RuntimeError("GOOGLE_API_KEY missing in .env or still contains placeholder value")

def main():
    print("Starting EduCoach locally...")
    
    if not api_key:
        raise RuntimeError("GOOGLE_API_KEY not found in environment")
    planner = build_planner_agent(api_key)
    print("Planner agent loaded.")

    # Test call
    response = planner.generate("Create a study plan for Python basics.")
    print("\nPlanner Response:\n", response)

if __name__ == "__main__":
    main()