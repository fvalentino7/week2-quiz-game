# quiz.py
class Quiz:
    def __init__(self, question: str, choices: list[str], answer: int):
        self.question = question
        self.choices = choices
        self.answer = answer  # Disimpan sebagai integer 1 sampai 4

    def display(self, number: int | None = None) -> None:
        prefix = f"Q{number}. " if number is not None else ""
        print(f"\n{prefix}{self.question}")
        for idx, choice in enumerate(self.choices, start=1):
            print(f"  {idx}. {choice}")

    def check_answer(self, user_answer: int) -> bool:
        return user_answer == self.answer

    def to_dict(self) -> dict:
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Quiz":
        return cls(
            question=str(data["question"]),
            choices=[str(c) for c in data["choices"]],
            answer=int(data["answer"]),
        )


def get_default_quizzes() -> list[Quiz]:
    return [
        Quiz(
            "Which protocol is stateless and commonly used for web communication?",
            ["FTP", "HTTP", "SSH", "SMTP"],
            2,
        ),
        Quiz(
            "What does SQL stand for?",
            [
                "Structured Query Language",
                "Simple Query Logic",
                "System Question Language",
                "Standard Queue List",
            ],
            1,
        ),
        Quiz(
            "Which Git command creates a new branch and switches to it immediately?",
            ["git branch -m", "git merge -b", "git checkout -b", "git pull -b"],
            3,
        ),
        Quiz(
            "Which Python data type is immutable?",
            ["list", "dict", "set", "tuple"],
            4,
        ),
        Quiz(
            "What HTTP status code indicates a resource was not found?",
            ["200", "301", "404", "500"],
            3,
        ),
    ]