from solver import SudokuSolver
from sudoku import Sudoku
from ui import SudokuUI


if __name__ == "__main__":
    # game = Sudoku.create_from_terminal()
    # Easy
    # game = Sudoku("5 3 -1 -1 7 -1 -1 -1 -1 6 -1 -1 1 9 5 -1 -1 -1 -1 9 8 -1 -1 -1 -1 6 -1 8 -1 -1 -1 6 -1 -1 -1 3 4 -1 -1 8 -1 3 -1 -1 1 7 -1 -1 -1 2 -1 -1 -1 6 -1 6 -1 -1 -1 -1 2 8 -1 -1 -1 -1 4 1 9 -1 -1 5 -1 -1 -1 -1 8 -1 -1 7 9")

    # Middle
    # game = Sudoku("-1 -1 -1 2 6 -1 7 -1 1 6 8 -1 -1 7 -1 -1 9 -1 1 9 -1 -1 -1 4 5 -1 -1 8 2 -1 1 -1 -1 -1 4 -1 -1 -1 4 6 -1 2 9 -1 -1 -1 5 -1 -1 -1 3 -1 2 8 -1 -1 9 3 -1 -1 -1 7 4 -1 4 -1 -1 5 -1 -1 3 6 7 -1 3 -1 1 8 -1 -1 -1")

    # Hard
    # game = Sudoku("1 -1 -1 -1 -1 7 -1 9 -1 -1 3 -1 -1 2 -1 -1 -1 8 -1 -1 9 6 -1 -1 5 -1 -1 -1 -1 5 3 -1 -1 9 -1 -1 -1 1 -1 -1 8 -1 -1 -1 2 6 -1 -1 -1 -1 4 -1 -1 -1 3 -1 -1 -1 -1 -1 -1 1 -1 -1 4 -1 -1 -1 -1 -1 -1 7 -1 -1 7 -1 -1 -1 3 -1 -1")

    # AI Escargot
    game = Sudoku("8 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 3 6 -1 -1 -1 -1 -1 -1 7 -1 -1 9 -1 2 -1 -1 -1 5 -1 -1 -1 7 -1 -1 -1 -1 -1 -1 -1 4 5 7 -1 -1 -1 -1 -1 1 -1 -1 -1 3 -1 -1 -1 1 -1 -1 -1 -1 6 8 -1 -1 8 5 -1 -1 -1 1 -1 -1 9 -1 -1 -1 -1 4 -1 -1")

    ui = SudokuUI(game)
    solver = SudokuSolver()
    inp = input("X, Y, Val: ").split(" ")
    while (inp[0] != ""):
        x, y, value = inp
        print(game.place(int(x), int(y), int(value)))
        inp = input("X, Y, Val: ").split(" ")

    print(solver.solve(game))
