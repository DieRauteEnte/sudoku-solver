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

    def create_from_terminal(self, size: int = 9) -> Sudoku:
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

    def get_value(self, row: int, col: int) -> int:
        return self.field[row][col].value
