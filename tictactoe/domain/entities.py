from dataclasses import dataclass
from enum import Enum
from typing import List, Optional

class Player(Enum):
    X = "X"
    O = "O"

@dataclass
class Move:
    row: int
    col: int
    player: Player

class Board:
    def __init__(self, size: int = 3):
        self.size = size
        self.grid: List[List[Optional[Player]]] = [[None for _ in range(size)] for _ in range(size)]

    def make_move(self, move: Move) -> None:
        if not (0 <= move.row < self.size and 0 <= move.col < self.size):
            raise ValueError("Move out of bounds")
        if self.grid[move.row][move.col] is not None:
            raise ValueError("Cell already occupied")
        self.grid[move.row][move.col] = move.player

    def is_full(self) -> bool:
        return all(cell is not None for row in self.grid for cell in row)

    def get_winner(self) -> Optional[Player]:
        # Check rows and columns
        for i in range(self.size):
            if all(self.grid[i][j] == self.grid[i][0] and self.grid[i][0] is not None for j in range(self.size)):
                return self.grid[i][0]
            if all(self.grid[j][i] == self.grid[0][i] and self.grid[0][i] is not None for j in range(self.size)):
                return self.grid[0][i]
        
        # Check diagonals
        if all(self.grid[i][i] == self.grid[0][0] and self.grid[0][0] is not None for i in range(self.size)):
            return self.grid[0][0]
        
        if all(self.grid[i][self.size - 1 - i] == self.grid[0][self.size - 1] and self.grid[0][self.size - 1] is not None for i in range(self.size)):
            return self.grid[0][self.size - 1]
            
        return None
