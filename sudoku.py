import copy
from typing import List


class CellEntry:
    value: int
    possibilities: int  # Bitmask showing what values are possible/marked

    def __init__(self, value: int, number_of_digits: int):
        self.value = value
        # Set number_of_digits amount of bits to 1, representing possible digits
        self.possibilities = (1 << number_of_digits) - 1


class Sudoku:
    field_size: int = 9
    cell_size: int = 3
    field: List[List[CellEntry]]

    def __init__(self, input_str: str):
        self.field = [[CellEntry(-1, self.cell_size**2) for _ in range(self.field_size)] for _ in range(self.field_size)]
        inputs = input_str.split(" ")

        # As field coordinate system starts at top left and x is on horizontal axis, we need to reverse the input
        for i, value in enumerate(inputs):
            self.field[i % self.field_size][i // self.field_size].value = int(value)

    def create_from_terminal(size: int = 9) -> Sudoku:
        inputs = []
        for _ in range(size**2):
            str_input = input("Input:")
            inputs.append(str_input if str_input != "-" else "-1")
        return Sudoku(" ".join(inputs))

    def __str__(self):
        out = []
        for y in range(0, self.field_size, self.cell_size):
            cell_column = []
            for j in range(self.cell_size):
                row = []
                for x in range(0, self.field_size, self.cell_size):
                    cell_row = []
                    for i in range(self.cell_size):
                        val = self.field[x+i][y+j].value
                        val = str(val) if val != -1 else "-"
                        cell_row.append(val)
                    row.append(" ".join(cell_row))
                cell_column.append("│".join(row))
            out.append("\n".join(cell_column))
        return ("\n" + (self.field_size * 2 - 1) * "─" + "\n").join(out)

    def is_filled(self) -> bool:
        """Checks if the sudoku is filled."""
        for x in range(self.field_size):
            for y in range(self.field_size):
                if self.field[x][y].value == -1:
                    return False
        return True

    def is_legal(self) -> bool:
        for x in range(self.field_size):
            for y in range(self.field_size):
                if self.field[x][y].value == -1:
                    continue
                if not self.is_placeable(x, y, self.field[x][y].value):
                    return False
        return True

    def place(self, x: int, y: int, value: int):
        if self.is_placeable(x, y, value):
            self.field[x][y].value = value
            return True
        return False

    def is_placeable(self, x: int, y: int, value: int):
        for i in range(self.field_size):
            if i != y and self.field[x][i].value == value:
                return False
            if i != x and self.field[i][y].value == value:
                return False

        cell_pos_x = x // self.cell_size
        cell_pos_y = y // self.cell_size
        for i in range(self.cell_size):
            for j in range(self.cell_size):
                x_test = cell_pos_x * self.cell_size + i
                y_test = cell_pos_y * self.cell_size + j
                if x_test == x and y_test == y:
                    continue
                if self.field[x_test][y_test].value == value:
                    return False
        return True


class SudokuSolver:

    def solve(self, sudoku: Sudoku):
        # First use a simple approach and set all single possibilities
        changed = True
        while (changed):
            self.set_singles(sudoku)
            changed = self.remove_all_possibilities(sudoku)
        if not sudoku.is_legal():
            return None
        if sudoku.is_filled():
            return sudoku

        # Then we possibly need to pick a possible value and try to solve, if not possible we need to backtrack
        x, y = self.find_best_cell(sudoku)
        for possibility in _get_bit_positions(sudoku.field[x][y].possibilities):
            new_sudoku = copy.deepcopy(sudoku)
            new_sudoku.field[x][y].value = possibility
            ret = self.solve(new_sudoku)
            if ret:
                return ret
        return None

    def set_singles(self, sudoku: Sudoku):
        for x in range(sudoku.field_size):
            for y in range(sudoku.field_size):
                entry = sudoku.field[x][y]
                if entry.value != -1:
                    continue
                if _is_single_bit(entry.possibilities):
                    entry.value = entry.possibilities.bit_length()

    def remove_all_possibilities(self, sudoku: Sudoku):
        changed = False
        for x in range(sudoku.field_size):
            for y in range(sudoku.field_size):
                if sudoku.field[x][y].value != -1:
                    continue
                if self.remove_possibilities(x, y, sudoku):
                    changed = True
        return changed

    def remove_possibilities(self, x: int, y: int, sudoku: Sudoku):
        remove_mask = 0
        for i in range(sudoku.field_size):
            val = sudoku.field[x][i].value
            if val != -1:
                remove_mask |= 1 << (val - 1)
            val = sudoku.field[i][y].value
            if val != -1:
                remove_mask |= 1 << (val - 1)

        cell_pos_x = x // sudoku.cell_size
        cell_pos_y = y // sudoku.cell_size
        for i in range(sudoku.cell_size):
            for j in range(sudoku.cell_size):
                val = sudoku.field[cell_pos_x * sudoku.cell_size + i][cell_pos_y * sudoku.cell_size + j].value
                if val != -1:
                    remove_mask |= 1 << (val - 1)

        before = sudoku.field[x][y].possibilities
        sudoku.field[x][y].possibilities &= ~remove_mask
        changed = before != sudoku.field[x][y].possibilities
        return changed

    def find_best_cell(self, sudoku: Sudoku) -> tuple[int, int]:
        best_x = 0
        best_y = 0
        lowest_possibilities = sudoku.cell_size ** 2 + 1  # Highest digit + 1
        for x in range(sudoku.field_size):
            for y in range(sudoku.field_size):
                if sudoku.field[x][y].value != -1:
                    continue
                possibilities = len(_get_bit_positions(sudoku.field[x][y].possibilities))
                if possibilities < lowest_possibilities:
                    best_x = x
                    best_y = y
                    lowest_possibilities = possibilities
        return (best_x, best_y)


def _is_single_bit(mask: int) -> bool:
    return mask != 0 and (mask & (mask - 1)) == 0


def _get_bit_positions(mask: int) -> list[int]:
    i = 0
    positions = []
    while (mask >> i) > 0:
        if mask & (1 << i) > 0:
            positions.append(i+1)
        i += 1
    return positions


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

    print(game)
    solver = SudokuSolver()
    inp = input("X, Y, Val: ").split(" ")
    while (inp[0] != ""):
        x, y, value = inp
        print(game.place(int(x), int(y), int(value)))
        print(game)
        inp = input("X, Y, Val: ").split(" ")

    print(solver.solve(game))
