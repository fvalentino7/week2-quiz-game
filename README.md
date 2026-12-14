# Terminal Quiz Game (Python OOP)

## 1. Project Overview
A terminal-based quiz game built with Python 3.10+ using Object-Oriented Programming (OOP) principles. Players can take multiple-choice quizzes, add new questions, inspect the saved question bank, and track their highest score across sessions.

## 2. Why I Chose This Topic
I chose **IT & Software Development Basics** because core concepts such as HTTP protocols, SQL, Git workflows, and Python data structures are essential to my daily software engineering studies and practical development work.

## 3. How to Run
1. Make sure **Python 3.10 or higher** is installed on your system.
2. Open a terminal inside the project root directory (`week2-quiz-game`).
3. Run the application:
   ```bash
   python main.py
   ```
   *(On Windows, you can also run `py main.py`)*

## 4. Feature List
- **Play Quiz:** Presents saved questions sequentially, validates user answers (`1`–`4`), gives instant feedback, and updates the best score.
- **Add Quiz:** Allows users to create and save new 4-choice questions directly from the terminal.
- **Quiz List:** Displays all stored questions along with their four choices and marked correct answers.
- **Check Score:** Shows the highest score recorded across game sessions.
- **Input Validation & Error Recovery:** Trims whitespace, rejects non-numeric, empty, or out-of-range inputs, handles `Ctrl+C` (`KeyboardInterrupt`) and `EOFError` safely, and automatically restores default quizzes if `state.json` is missing or corrupted.

## 5. File Structure
```text
week2-quiz-game/
├── docs/
│   └── screenshots/  # Development, execution, and Git graph screenshots
├── main.py           # Entry point and global safe-exit handler (Ctrl+C / EOFError)
├── quiz.py           # Quiz class definition and 5 default IT quiz questions
├── game.py           # QuizGame class handling menu flow, validation, and JSON file I/O
├── state.json        # UTF-8 JSON file storing quizzes and best_score
├── .gitignore        # Excludes Python bytecode cache (__pycache__/)
└── README.md         # Project documentation
```

## 6. Data File Description (`state.json`)
- **Path:** `./state.json` (located in the project root folder)
- **Role:** Persists the quiz list and the player's highest score in `UTF-8` JSON format so data remains saved after closing the program.
- **Structure:**
```json
{
  "quizzes": [
    {
      "question": "Which protocol is stateless and commonly used for web communication?",
      "choices": [
        "FTP",
        "HTTP",
        "SSH",
        "SMTP"
      ],
      "answer": 2
    }
  ],
  "best_score": 5
}
```

## 7. Screenshots

### Development Environment
![Development Environment](docs/screenshots/dev_environment.png)

### Program Execution (Play, Add, List, Score, Exit)
![Play Quiz Start](docs/screenshots/program_1.png)
![Play Quiz Score](docs/screenshots/program_2.png)
![Add Quiz and List](docs/screenshots/program_3.png)
![Quiz List Complete](docs/screenshots/program_4.png)
![Check Score and Exit](docs/screenshots/program_5.png)

### Git Commit History & Branch Graph
![Git Log Graph](docs/screenshots/git_graph.png)

---
Verified via repository clone and pull workflow.