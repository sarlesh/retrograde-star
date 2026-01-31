import sys
import os

# Ensure the project root is in the python path
sys.path.append(os.getcwd())

from tictactoe.use_cases.game_service import GameService
from tictactoe.adapters.console_ui import ConsoleUI

def main():
    game_service = GameService()
    console_ui = ConsoleUI(game_service)
    console_ui.start()

if __name__ == "__main__":
    main()
