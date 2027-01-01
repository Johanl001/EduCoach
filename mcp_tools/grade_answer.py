import re
from typing import Dict, Any


def _normalize_text(text: str) -> str:
    """Normalize text for comparison: strip, lowercase, remove punctuation, normalize numbers."""
    text = text.strip().lower()
    # Remove trailing punctuation
    text = re.sub(r"[.,!?;:]+$", "", text)
    # Normalize decimal numbers that are whole numbers: "4.0" -> "4", "100.00" -> "100"
    text = re.sub(r"^(\d+)\.0+$", r"\1", text)
    return text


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
    # Normalize answers for comparison (numbers, punctuation, case)
    normalized_student = _normalize_text(student_answer)
    normalized_correct = _normalize_text(correct_answer)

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
    # Strip whitespace and uppercase both choices for comparison
    normalized_student = student_choice.strip().upper()
    normalized_correct = correct_choice.strip().upper()

    # Check if choice is correct
    is_correct = normalized_student == normalized_correct

    # Calculate score
    score = points if is_correct else 0

    # Generate feedback — lookup options with uppercase key
    if is_correct:
        feedback = "Correct! Well done."
    else:
        correct_text = options.get(normalized_correct, "Unknown")
        feedback = f"Incorrect. The correct answer is {normalized_correct}: {correct_text}"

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