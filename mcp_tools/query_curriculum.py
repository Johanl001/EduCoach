import os
from typing import List, Dict, Any

def query_curriculum(subject: str, grade_level: int, topic: str = "") -> List[Dict[str, Any]]:
    """
    Query curriculum documents for a specific subject and grade level.
    
    Args:
        subject (str): Subject area (e.g., "Math", "Science")
        grade_level (int): Grade level (1-12)
        topic (str): Specific topic within the subject (optional)
        
    Returns:
        List[Dict[str, Any]]: List of curriculum resources
    """
    # For this MVP, we'll simulate curriculum data
    # In a full implementation, this would query a RAG system
    
    curriculum_data = {
        "Math": {
            10: [
                {
                    "title": "Algebra Basics",
                    "description": "Introduction to algebraic expressions and equations",
                    "difficulty": "Beginner",
                    "estimated_time": "45 minutes",
                    "prerequisites": []
                },
                {
                    "title": "Linear Equations",
                    "description": "Solving linear equations in one variable",
                    "difficulty": "Intermediate",
                    "estimated_time": "60 minutes",
                    "prerequisites": ["Algebra Basics"]
                },
                {
                    "title": "Quadratic Equations",
                    "description": "Solving quadratic equations using various methods",
                    "difficulty": "Advanced",
                    "estimated_time": "90 minutes",
                    "prerequisites": ["Linear Equations"]
                }
            ]
        },
        "Science": {
            10: [
                {
                    "title": "Chemical Reactions",
                    "description": "Understanding types of chemical reactions",
                    "difficulty": "Beginner",
                    "estimated_time": "50 minutes",
                    "prerequisites": []
                },
                {
                    "title": "Periodic Table",
                    "description": "Organization and properties of elements",
                    "difficulty": "Intermediate",
                    "estimated_time": "55 minutes",
                    "prerequisites": ["Chemical Reactions"]
                }
            ]
        }
    }
    
    # Normalize subject to title case for case-insensitive lookup
    normalized_subject = subject.strip().title()

    # Return matching curriculum items
    if normalized_subject in curriculum_data and grade_level in curriculum_data[normalized_subject]:
        if topic:
            # Filter by topic if provided
            return [item for item in curriculum_data[normalized_subject][grade_level]
                   if topic.lower() in item["title"].lower() or topic.lower() in item["description"].lower()]
        return curriculum_data[normalized_subject][grade_level]

    return []

def list_available_subjects() -> List[str]:
    """
    List all available subjects in the curriculum.
    
    Returns:
        List[str]: List of available subjects
    """
    return ["Math", "Science"]

if __name__ == "__main__":
    # Test the functions
    math_curriculum = query_curriculum("Math", 10)
    print("Math Curriculum for Grade 10:")
    for item in math_curriculum:
        print(f"- {item['title']}: {item['description']}")
    
    print("\nAvailable Subjects:", list_available_subjects())