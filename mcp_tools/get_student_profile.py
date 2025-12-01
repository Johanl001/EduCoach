import json
import os
from typing import Dict, Any

def get_student_profile(student_id: str) -> Dict[str, Any]:
    """
    Retrieve a student's profile from the memory bank.
    
    Args:
        student_id (str): Unique identifier for the student
        
    Returns:
        Dict[str, Any]: Student profile data
    """
    # Load student memory
    memory_file = "memory/student_memory.json"
    if not os.path.exists(memory_file):
        return {}
    
    with open(memory_file, 'r') as f:
        data = json.load(f)
    
    # Return student profile if exists
    if 'students' in data and student_id in data['students']:
        return data['students'][student_id]
    
    return {}

def save_student_profile(student_id: str, profile: Dict[str, Any]) -> None:
    """
    Save a student's profile to the memory bank.
    
    Args:
        student_id (str): Unique identifier for the student
        profile (Dict[str, Any]): Student profile data
    """
    # Load existing data
    memory_file = "memory/student_memory.json"
    data = {}
    
    if os.path.exists(memory_file):
        with open(memory_file, 'r') as f:
            data = json.load(f)
    
    # Ensure students key exists
    if 'students' not in data:
        data['students'] = {}
    
    # Update student profile
    data['students'][student_id] = profile
    
    # Save back to file
    with open(memory_file, 'w') as f:
        json.dump(data, f, indent=2)

if __name__ == "__main__":
    # Test the functions
    test_profile = {
        "name": "Test Student",
        "grade_level": 10,
        "subjects": ["Math", "Science"],
        "learning_preferences": ["visual", "hands-on"],
        "goals": ["Improve algebra skills", "Prepare for SAT"]
    }
    
    save_student_profile("test_student_01", test_profile)
    retrieved_profile = get_student_profile("test_student_01")
    print("Retrieved Profile:", retrieved_profile)