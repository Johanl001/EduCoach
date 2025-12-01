# EduCoach

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An AI-powered educational assistant system built with Google ADK, Gemini API, and Python.

EduCoach is an intelligent tutoring system that helps students with personalized learning plans, curriculum guidance, and academic scheduling.

## Project Structure

```
educoach/
│
├── agents/
│   ├── __init__.py
│   ├── planner_agent.py
│   ├── tutor_agent.py
│   ├── evaluator_agent.py
│   └── scheduler_agent.py
│
├── mcp_tools/
│   ├── __init__.py
│   ├── get_student_profile.py
│   ├── query_curriculum.py
│   ├── grade_answer.py
│   └── calendar_api.py
│
├── memory/
│   └── student_memory.json
│
├── rag/
│   └── seed_docs/
│       └── example.txt
│
├── run.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd educoach
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   # OR
   source venv/bin/activate  # macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Obtain a Gemini API key:
   - Visit [Google AI Studio](https://aistudio.google.com/)
   - Create an API key

5. Create a `.env` file with your Gemini API key:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

6. Run the application:
   ```bash
   python run.py
   ```

## Current Implementation Status

✅ Project structure created
✅ Basic Planner Agent implemented (using Google Generative AI directly)
✅ All agent skeletons created (planner, tutor, evaluator, scheduler)
✅ MCP tools skeleton created
✅ Environment setup verified
⚠️  Full ADK LlmAgent integration pending (due to package installation issues)

## Architecture Overview

EduCoach follows a modular architecture with the following components:

- **Agents**: Independent AI agents for different educational tasks
- **MCP Tools**: Functions that agents can call to perform specific actions
- **Memory**: Persistent storage for student data
- **RAG**: Retrieval-Augmented Generation for curriculum content

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Next Steps

Choose one of the following to implement next:

### B) Implement the Tutor Agent (teaching + practice problems)

### C) Implement MCP Tool JSON + Python code for:
* get_student_profile
* query_curriculum
* grade_answer
* calendar_api

### D) Add the Memory Bank (local JSON storage with updates)

### E) Add RAG workflow for curriculum documents

### F) Create a FastAPI local backend for UI integration

Please select an option (B-F) to continue development.

Note: Option A (Full ADK LlmAgent) is temporarily on hold due to package installation issues.