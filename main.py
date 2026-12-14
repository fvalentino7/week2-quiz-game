# main.py
import sys
from game import QuizGame


def main() -> None:
    game = None
    try:
        game = QuizGame("state.json")
        game.run()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted. Saving data and exiting safely...")
        if game is not None:
            game.save_state()
        sys.exit(0)


if __name__ == "__main__":
    main()