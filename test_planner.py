import os
from dotenv import load_dotenv
from agents.planner_agent import build_planner_agent

# Load environment variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key or api_key == "YOUR_KEY_HERE":
    print("⚠️  Warning: API key not set or is placeholder value")
    print("Some tests may fail without a valid API key")

print("🧪 Testing planner agent...")

try:
    planner = build_planner_agent(api_key)
    print("✅ Planner agent created successfully")
    print(f"✅ Agent type: {type(planner)}")
    
    # Test the generate method if we have a valid API key
    if api_key and api_key != "YOUR_KEY_HERE":
        print("\nTesting generate method...")
        response = planner.generate("Hello, what is your purpose?")
        print("✅ Generate method works")
        print(f"Response: {response[:100]}...")
    else:
        print("\nSkipping generate test (no valid API key)")
except Exception as e:
    print(f"❌ Failed to create planner agent: {e}")
    import traceback
    traceback.print_exc()

print("\n🏁 Planner agent testing complete!")