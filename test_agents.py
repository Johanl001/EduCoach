import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key or api_key == "YOUR_KEY_HERE":
    print("⚠️  Warning: API key not set or is placeholder value")
    print("Some tests may fail without a valid API key")
    api_key = "test-key"  # Placeholder for testing

print("🧪 Testing agent imports...")

try:
    from agents.planner_agent import build_planner_agent
    print("✅ Planner agent imported successfully")
except Exception as e:
    print(f"❌ Failed to import planner agent: {e}")

try:
    from agents.tutor_agent import build_tutor_agent
    print("✅ Tutor agent imported successfully")
except Exception as e:
    print(f"❌ Failed to import tutor agent: {e}")

try:
    from agents.evaluator_agent import build_evaluator_agent
    print("✅ Evaluator agent imported successfully")
except Exception as e:
    print(f"❌ Failed to import evaluator agent: {e}")

try:
    from agents.scheduler_agent import build_scheduler_agent
    print("✅ Scheduler agent imported successfully")
except Exception as e:
    print(f"❌ Failed to import scheduler agent: {e}")

print("\n🏁 Agent import testing complete!")