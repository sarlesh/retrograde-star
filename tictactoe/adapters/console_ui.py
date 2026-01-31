import sys
from tictactoe.use_cases.game_service import GameService
from tictactoe.domain.entities import Player

class ConsoleUI:
    def __init__(self, game_service: GameService):
        self.game_service = game_service

    def display_board(self, state):
        grid = state["grid"]
        print("\n  0 1 2")
        for i, row in enumerate(grid):
            row_str = " ".join([cell.value if cell else "." for cell in row])
            print(f"{i} {row_str}")
        print()

    def start(self):
        print("Welcome to Clean Architecture Tic-Tac-Toe!")
        
        while not self.game_service.is_game_over():
            state = self.game_service.get_game_state()
            self.display_board(state)
            current_player = state["current_player"]
            print(f"Player {current_player.value}'s turn.")
            
            try:
                user_input = input("Enter row and col (e.g., 0 1): ").strip()
                if not user_input:
                    continue
                parts = user_input.split()
                if len(parts) != 2:
                    print("Invalid input. Please enter two numbers separated by space.")
                    continue
                
                row, col = map(int, parts)
                success, message = self.game_service.play_turn(row, col)
                if not success:
                    print(f"Error: {message}")
            except ValueError:
                print("Invalid input. Please enter valid integers.")
            except (KeyboardInterrupt, EOFError):
                print("\nExiting game.")
                sys.exit(0)

        # Game over
        final_state = self.game_service.get_game_state()
        self.display_board(final_state)
        winner = final_state["winner"]
        if winner:
            print(f"Player {winner.value} wins!")
        else:
            print("It's a draw!")
