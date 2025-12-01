import google.generativeai as genai
from mcp_tools.get_student_profile import get_student_profile
from mcp_tools.query_curriculum import query_curriculum
from mcp_tools.grade_answer import grade_answer
from mcp_tools.calendar_api import get_upcoming_events


def build_planner_agent(api_key: str):
    """
    Planner Agent using Gemini Flash with basic functionality.
    """
    # Configure the API key
    genai.configure(api_key=api_key)
    
    # Create the model
    model = genai.GenerativeModel(model_name="gemini-2.0-flash")
    
    class Planner:
        def __init__(self, model):
            self.model = model

        def generate(self, prompt):
            result = self.model.generate_content(prompt)
            return result.text

    return Planner(model)