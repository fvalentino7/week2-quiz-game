# game.py
import json
import os
from quiz import Quiz, get_default_quizzes


class QuizGame:
    def __init__(self, filepath: str = "state.json"):
        self.filepath = filepath
        self.quizzes: list[Quiz] = []
        self.best_score: int | None = None
        self.load_state()

    def load_state(self) -> None:
        if not os.path.exists(self.filepath):
            self.quizzes = get_default_quizzes()
            self.best_score = None
            self.save_state()
            return

        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict) or "quizzes" not in data or "best_score" not in data:
                raise ValueError("Invalid JSON structure.")

            loaded_quizzes = []
            for item in data["quizzes"]:
                if (
                    not isinstance(item, dict)
                    or "question" not in item
                    or "choices" not in item
                    or "answer" not in item
                    or len(item["choices"]) != 4
                    or not (1 <= int(item["answer"]) <= 4)
                ):
                    raise ValueError("Corrupted quiz entry.")
                loaded_quizzes.append(Quiz.from_dict(item))

            self.quizzes = loaded_quizzes
            raw_best = data["best_score"]
            self.best_score = int(raw_best) if raw_best is not None else None

        except (json.JSONDecodeError, ValueError, TypeError, OSError):
            print("\n[Warning] state.json is broken or unreadable. Restoring default quizzes...")
            self.quizzes = get_default_quizzes()
            self.best_score = None
            self.save_state()

    def save_state(self) -> None:
        payload = {
            "quizzes": [q.to_dict() for q in self.quizzes],
            "best_score": self.best_score,
        }
        try:
            with open(self.filepath, "w", encoding="utf-8") as file:
                json.dump(payload, file, indent=2, ensure_ascii=False)
        except OSError as err:
            print(f"\n[Error] Failed to save data to {self.filepath}: {err}")

    def get_valid_int(self, prompt: str, min_val: int, max_val: int) -> int:
        while True:
            raw = input(prompt).strip()
            if not raw:
                print(f"Input cannot be empty. Enter a number from {min_val} to {max_val}.")
                continue
            try:
                value = int(raw)
            except ValueError:
                print(f"Invalid input. Enter a number from {min_val} to {max_val}.")
                continue

            if value < min_val or value > max_val:
                print(f"Out of range. Enter a number from {min_val} to {max_val}.")
                continue
            return value

    def get_non_empty_text(self, prompt: str) -> str:
        while True:
            text = input(prompt).strip()
            if not text:
                print("Input cannot be empty. Please enter valid text.")
                continue
            return text

    def show_menu(self) -> None:
        print("\n========================================")
        print(" My Quiz Game")
        print("========================================")
        print(" 1. Play Quiz")
        print(" 2. Add Quiz")
        print(" 3. Quiz List")
        print(" 4. Check Score")
        print(" 5. Exit")
        print("========================================")

    def play_quiz(self) -> None:
        if not self.quizzes:
            print("\nNo quizzes available. Please add a quiz first.")
            return

        score = 0
        total = len(self.quizzes)
        print(f"\n--- Starting Quiz ({total} Questions) ---")

        for idx, quiz in enumerate(self.quizzes, start=1):
            quiz.display(number=idx)
            user_ans = self.get_valid_int("Your answer (1-4): ", 1, 4)
            if quiz.check_answer(user_ans):
                print("Correct!")
                score += 1
            else:
                correct_text = quiz.choices[quiz.answer - 1]
                print(f"Wrong! The correct answer is {quiz.answer}. {correct_text}")

        print("\n========================================")
        print(f" Quiz Finished! Score: {score} / {total}")
        if self.best_score is None or score > self.best_score:
            self.best_score = score
            self.save_state()
            print(f" New Best Score: {self.best_score}!")
        print("========================================")

    def add_quiz(self) -> None:
        print("\n--- Add New Quiz ---")
        question = self.get_non_empty_text("Enter question: ")
        choices = []
        for i in range(1, 5):
            choice = self.get_non_empty_text(f"Enter choice {i}: ")
            choices.append(choice)
        answer = self.get_valid_int("Enter correct answer number (1-4): ", 1, 4)

        new_quiz = Quiz(question=question, choices=choices, answer=answer)
        self.quizzes.append(new_quiz)
        self.save_state()
        print("New quiz added and saved to state.json!")

    def show_quiz_list(self) -> None:
        if not self.quizzes:
            print("\nNo quizzes available.")
            return

        print(f"\n--- Saved Quizzes ({len(self.quizzes)}) ---")
        for idx, quiz in enumerate(self.quizzes, start=1):
            print(f"{idx}. {quiz.question}")
            for c_idx, choice in enumerate(quiz.choices, start=1):
                marker = " [Answer]" if c_idx == quiz.answer else ""
                print(f"     {c_idx}) {choice}{marker}")
    def check_score(self) -> None:
        print("\n--- Best Score ---")
        if self.best_score is None:
            print("No quiz has been played yet.")
        else:
            print(f"Your current best score is: {self.best_score}")

    def run(self) -> None:
        while True:
            self.show_menu()
            choice = self.get_valid_int(" Choose (1-5): ", 1, 5)
            if choice == 1:
                self.play_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_quiz_list()
            elif choice == 4:
                self.check_score()
            elif choice == 5:
                self.save_state()
                print("Progress saved. Goodbye!")
                break