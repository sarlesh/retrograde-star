# Tic-Tac-Toe in Clean Architecture 🐍

A Clean Architecture implementation of the classic Tic-Tac-Toe game in Python. This project demonstrates how to decouple business logic from the user interface and external frameworks using the Dependency Rule.

## 🏗 Architecture

The project is organized into concentric layers, adhering to Clean Architecture principles:

1.  **Domain (`tictactoe/domain`)**: The core inner layer. Contains entities (`Board`, `Player`, `Move`) and pure business logic. It has ZERO dependencies on outer layers.
2.  **Use Cases (`tictactoe/use_cases`)**: Application business rules. The `GameService` orchestrates the flow of data to and from the entities, and directs those entities to use their Critical Business Rules to achieve the use case goal.
3.  **Adapters (`tictactoe/adapters`)**: Interface adapters. The `ConsoleUI` converts data from the drivers (User Input) into the form most convenient for the Use Cases and Entities.
4.  **Main (`main.py`)**: The Composition Root. It assembles the dependencies and starts the application.

## 📂 Project Structure

```text
.
├── main.py                  # Entry Point & Dependency Injection
├── tictactoe/
│   ├── domain/              # Entities & Enterprise Logic
│   │   └── entities.py
│   ├── use_cases/           # Application Business Rules
│   │   └── game_service.py
│   └── adapters/            # Interface Adapters (UI, DB, etc.)
│       └── console_ui.py
└── README.md
```

## 🚀 How to Run

### Prerequisites
*   Python 3.x

### Running the Game
Execute the `main.py` file from the project root:

```bash
python main.py
```

## 🎮 How to Play
1.  The game is played on a 3x3 grid.
2.  Players take turns entering coordinates.
3.  Enter coordinates as `row col` (e.g., `0 1` for top row, middle column).
4.  The first player to get 3 of their marks in a row (up, down, across, or diagonally) is the winner.
5.  When all 9 squares are full, the game is over.

---
*Built with ❤️ using Python and Clean Architecture.*
