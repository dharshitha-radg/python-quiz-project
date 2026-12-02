import json
import random
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
QUESTIONS_FILE = BASE_DIR / "questions.json"
RESULTS_FILE = BASE_DIR / "results.json"


def load_questions():
    """Load the question bank from questions.json."""
    try:
        with QUESTIONS_FILE.open("r", encoding="utf-8") as file:
            questions = json.load(file)
        if not isinstance(questions, list) or not questions:
            raise ValueError("The question bank is empty or invalid.")
        return questions
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as error:
        print(f"\nUnable to load questions: {error}")
        return []


def load_results():
    """Load saved quiz results. Return an empty list if no results exist yet."""
    try:
        with RESULTS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_result(result):
    results = load_results()
    results.append(result)
    with RESULTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)


def show_rules():
    print("\n" + "=" * 40)
    print("              QUIZ RULES")
    print("=" * 40)
    rules = [
        "The quiz contains multiple-choice questions.",
        "Each question has four options: A, B, C and D.",
        "Enter only A, B, C or D as your answer.",
        "Each correct answer carries one mark.",
        "There is no negative marking for wrong answers.",
        "A question will not be repeated in the same quiz.",
        "Your result will be saved and can be viewed later."
    ]
    for number, rule in enumerate(rules, start=1):
        print(f"{number}. {rule}")
    print("=" * 40)


def get_performance(percentage):
    if percentage < 40:
        return "Good!"
    elif percentage < 60:
        return "Very Good!"
    return "Excellent!"


def display_result(result):
    print("\n" + "=" * 40)
    print("             FINAL QUIZ RESULT")
    print("=" * 40)
    print(f"Total Questions : {result['total_questions']}")
    print(f"Correct Answers : {result['correct_answers']}")
    print(f"Incorrect Answers: {result['incorrect_answers']}")
    print(f"Score           : {result['correct_answers']}/{result['total_questions']}")
    print(f"Percentage      : {result['percentage']:.1f}%")
    print(f"Performance     : {result['performance']}")
    print("=" * 40)


def start_quiz():
    questions = load_questions()
    if not questions:
        return

    # Shuffle the bank and take up to 10 questions. This prevents repetition
    # within one quiz because each selected question is used only once.
    quiz_questions = random.sample(questions, min(10, len(questions)))
    total = len(quiz_questions)
    correct = 0

    print("\nQuiz started! All the best!\n")

    for index, question in enumerate(quiz_questions, start=1):
        print("-" * 40)
        print(f"Question {index} of {total}\n")
        print(f"Q{index}. {question['question']}")
        for option, answer_text in question["options"].items():
            print(f"{option}. {answer_text}")

        while True:
            user_answer = input("\nEnter your answer (A/B/C/D): ").strip().upper()
            if user_answer in ("A", "B", "C", "D"):
                break
            print("Invalid input. Please enter A, B, C or D.")

        correct_answer = question["answer"].upper()
        if user_answer == correct_answer:
            print("Correct Answer!")
            correct += 1
        else:
            print("Incorrect Answer!")
            print(
                f"Correct Answer: {correct_answer}. "
                f"{question['options'][correct_answer]}"
            )

    incorrect = total - correct
    percentage = (correct / total) * 100 if total else 0
    result = {
        "date": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
        "total_questions": total,
        "correct_answers": correct,
        "incorrect_answers": incorrect,
        "percentage": percentage,
        "performance": get_performance(percentage)
    }

    save_result(result)
    display_result(result)
    print("Your result has been saved successfully.")


def view_previous_results():
    results = load_results()
    print("\n" + "=" * 40)
    print("          USER'S PREVIOUS RESULTS")
    print("=" * 40)

    if not results:
        print("No previous results found. Please attend a quiz first.")
        print("=" * 40)
        return

    for number, result in enumerate(results, start=1):
        print(f"\nAttempt {number} - {result.get('date', 'Date not available')}")
        print(f"Total Questions  : {result['total_questions']}")
        print(f"Correct Answers  : {result['correct_answers']}")
        print(f"Incorrect Answers: {result['incorrect_answers']}")
        print(f"Score            : {result['correct_answers']}/{result['total_questions']}")
        print(f"Percentage       : {result['percentage']:.1f}%")
        print(f"Performance      : {result['performance']}")
    print("\n" + "=" * 40)


def main():
    while True:
        print("\n" + "*" * 40)
        print("       WELCOME TO PYTHON QUIZ SYSTEM")
        print("*" * 40)
        print("1. Start Quiz")
        print("2. View Quiz Rules")
        print("3. View Previous Results")
        print("4. Exit")
        print("*" * 40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            start_quiz()
        elif choice == "2":
            show_rules()
        elif choice == "3":
            view_previous_results()
        elif choice == "4":
            print("\nThank you for participating in the Quiz!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
