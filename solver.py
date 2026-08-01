import copy
import typing

if typing.TYPE_CHECKING:
    from sudoku import Sudoku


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
