import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check if API key is set
api_key = os.getenv("GOOGLE_API_KEY")

if api_key and api_key != "YOUR_KEY_HERE":
    print("✅ GOOGLE_API_KEY is set correctly")
else:
    print("❌ GOOGLE_API_KEY is not set or is still the placeholder value")
    print("Please update the .env file with your actual API key")

# Check if required files exist
required_files = [
    "agents/__init__.py",
    "agents/planner_agent.py",
    "mcp_tools/__init__.py",
    "mcp_tools/get_student_profile.py",
    "mcp_tools/query_curriculum.py",
    "mcp_tools/grade_answer.py",
    "mcp_tools/calendar_api.py",
    "memory/student_memory.json",
    "rag/seed_docs/example.txt",
    "requirements.txt",
    ".env"
]

import os
base_path = os.getcwd()

print("\n📁 Checking project structure:")
for file in required_files:
    full_path = os.path.join(base_path, file)
    if os.path.exists(full_path):
        print(f"  ✅ {file}")
    else:
        print(f"  ❌ {file} (missing)")

print("\nSetup verification complete!")