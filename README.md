# Python Quiz and Score Management System

A beginner-friendly, console-based Python project.

## Features
- Start a multiple-choice quiz.
- Display questions one by one with four options.
- Validate answers (only A, B, C or D are accepted).
- Show whether an answer is correct and reveal the correct answer if it is wrong.
- Calculate score, percentage and performance.
- Avoid repeating a question within the same quiz.
- Display quiz rules.
- Save and display previous quiz results.

## Requirements
- Python 3.8 or later
- No external packages are required.

## How to run in VS Code
1. Extract `Quiz_Score_Management_System.zip`.
2. Open VS Code.
3. Select **File → Open Folder** and choose the extracted `Quiz_Score_Management_System` folder.
4. Open `main.py`.
5. Open the VS Code terminal using **Terminal → New Terminal**.
6. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use:

   ```bash
   py main.py
   ```

7. Choose 1, 2, 3 or 4 from the menu.

## Project files
- `main.py` – main program and quiz logic.
- `questions.json` – question bank. You can add more questions using the same JSON structure.
- `results.json` – created automatically after the first completed quiz; stores previous results.

## Performance calculation
- Below 40%: Good!
- 40% to below 60%: Very Good!
- 60% and above: Excellent!

## Notes
- The quiz randomly selects up to 10 questions from the question bank.
- A question cannot repeat during a single attempt.
- Previous results are stored locally in `results.json`.
- If you want to reset previous results, close the program and delete `results.json`.
