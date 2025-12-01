from typing import Dict, Any, Tuple

def grade_answer(question: str, student_answer: str, correct_answer: str, points: int = 1) -> Dict[str, Any]:
    """
    Grade a student's answer to a question.
    
    Args:
        question (str): The question that was asked
        student_answer (str): The student's response
        correct_answer (str): The correct answer
        points (int): Maximum points for the question
        
    Returns:
        Dict[str, Any]: Grading result with score and feedback
    """
    # For this MVP, we'll implement a simple string matching approach
    # In a full implementation, this would use an LLM for more sophisticated grading
    
    # Normalize answers for comparison
    normalized_student = student_answer.strip().lower()
    normalized_correct = correct_answer.strip().lower()
    
    # Check if answer is correct
    is_correct = normalized_student == normalized_correct
    
    # Calculate score
    score = points if is_correct else 0
    
    # Generate feedback
    if is_correct:
        feedback = "Correct! Well done."
    else:
        feedback = f"Incorrect. The correct answer is: {correct_answer}"
    
    return {
        "question": question,
        "student_answer": student_answer,
        "correct_answer": correct_answer,
        "is_correct": is_correct,
        "score": score,
        "max_score": points,
        "feedback": feedback
    }

def grade_multiple_choice(question: str, student_choice: str, correct_choice: str, 
                         options: Dict[str, str], points: int = 1) -> Dict[str, Any]:
    """
    Grade a multiple choice question.
    
    Args:
        question (str): The question that was asked
        student_choice (str): The student's choice (e.g., "A", "B", "C", "D")
        correct_choice (str): The correct choice
        options (Dict[str, str]): Dictionary mapping choices to their text
        points (int): Maximum points for the question
        
    Returns:
        Dict[str, Any]: Grading result with score and feedback
    """
    # Check if choice is correct
    is_correct = student_choice.upper() == correct_choice.upper()
    
    # Calculate score
    score = points if is_correct else 0
    
    # Generate feedback
    if is_correct:
        feedback = "Correct! Well done."
    else:
        correct_text = options.get(correct_choice, "Unknown")
        feedback = f"Incorrect. The correct answer is {correct_choice}: {correct_text}"
    
    return {
        "question": question,
        "student_choice": student_choice,
        "correct_choice": correct_choice,
        "options": options,
        "is_correct": is_correct,
        "score": score,
        "max_score": points,
        "feedback": feedback
    }

if __name__ == "__main__":
    # Test the functions
    result1 = grade_answer(
        question="What is 2 + 2?",
        student_answer="4",
        correct_answer="4"
    )
    print("Grading Result 1:", result1)
    
    result2 = grade_answer(
        question="What is the capital of France?",
        student_answer="London",
        correct_answer="Paris"
    )
    print("Grading Result 2:", result2)
    
    mc_options = {
        "A": "Photosynthesis",
        "B": "Respiration",
        "C": "Digestion",
        "D": "Circulation"
    }
    
    result3 = grade_multiple_choice(
        question="What process do plants use to convert sunlight into energy?",
        student_choice="A",
        correct_choice="A",
        options=mc_options
    )
    print("Grading Result 3:", result3)