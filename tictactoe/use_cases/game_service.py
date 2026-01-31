from typing import Optional, Tuple
from tictactoe.domain.entities import Board, Player, Move

class GameService:
    def __init__(self):
        self.board = Board()
        self.current_player = Player.X
        self.winner: Optional[Player] = None

    def play_turn(self, row: int, col: int) -> Tuple[bool, str]:
        if self.winner or self.board.is_full():
            return False, "Game is over"

        try:
            move = Move(row=row, col=col, player=self.current_player)
            self.board.make_move(move)
            
            self.winner = self.board.get_winner()
            if not self.winner:
                self.switch_turn()
            return True, "Move accepted"
        except ValueError as e:
            return False, str(e)

    def switch_turn(self):
        self.current_player = Player.O if self.current_player == Player.X else Player.X

    def is_game_over(self) -> bool:
        return self.winner is not None or self.board.is_full()

    def get_game_state(self):
        return {
            "grid": self.board.grid,
            "current_player": self.current_player,
            "winner": self.winner,
            "is_full": self.board.is_full()
        }
