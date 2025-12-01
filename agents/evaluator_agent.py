import google.generativeai as genai

def build_evaluator_agent(api_key: str):
    """
    Evaluator Agent using Gemini Flash.
    """
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(model_name="gemini-2.0-flash")

    class Evaluator:
        def __init__(self, model):
            self.model = model

        def generate_response(self, prompt):
            result = self.model.generate_content(prompt)
            return result.text

    return Evaluator(model)