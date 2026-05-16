from typing import List

class Entry:
    value: int
    possibilities: int # Bitmask showing what values are possible/marked

    def __init__(self, value:int):
        self.value = value


class Sudoku:
    field_size: int = 9
    cell_size: int = 3
    field: List[List[Entry]]

    def __init__(self, input_str: str):
        self.field = [[Entry(-1) for _ in range(self.field_size)] for _ in range(self.field_size)]
        inputs = input_str.split(" ")

        #As field coordinate system starts at top left and x is on horizontal axis, we need to reverse the input
        for i, value in enumerate(inputs):
            self.field[i % self.field_size][i // self.field_size].value = int(value)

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

    def place(self, x: int, y: int, value: int):
        if self.is_placeable(x, y, value):
            self.field[x][y].value = value
            return True
        return False

    def is_placeable(self, x: int, y: int, value: int):
        for i in range(self.field_size):
            if self.field[x][i].value == value:
                return False
            if self.field[i][y].value == value:
                return False
        
        cell_pos_x = x //self.cell_size
        cell_pos_y = y //self.cell_size
        for i in range(self.cell_size):
            for j in range(self.cell_size):
                if self.field[cell_pos_x + i][cell_pos_y + j].value == value:
                    return False
        return True
    
if __name__ == "__main__":
    game = Sudoku("5 3 -1 -1 7 -1 -1 -1 -1 6 -1 -1 1 9 5 -1 -1 -1 -1 9 8 -1 -1 -1 -1 6 -1 8 -1 -1 -1 6 -1 -1 -1 3 4 -1 -1 8 -1 3 -1 -1 1 7 -1 -1 -1 2 -1 -1 -1 6 -1 6 -1 -1 -1 -1 2 8 -1 -1 -1 -1 4 1 9 -1 -1 5 -1 -1 -1 -1 8 -1 -1 7 9")
    print(game)
    while(True):
        x, y, value = input("X, Y, Val:").split(" ")
        print(game.place(int(x), int(y), int(value)))
        print(game)