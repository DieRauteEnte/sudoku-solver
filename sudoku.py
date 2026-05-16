from typing import List

class Entry:
    value: int
    possibilities: int # Bitmask showing what values are possible/marked

    def __init__(self, value:int, number_of_digits: int):
        self.value = value
        self.possibilities = (1 << number_of_digits) - 1 # Set number_of_digits amount of bits to 1, representing possible digits

class Sudoku:
    field_size: int = 9
    cell_size: int = 3
    field: List[List[Entry]]

    def __init__(self, input_str: str):
        self.field = [[Entry(-1, self.cell_size**2) for _ in range(self.field_size)] for _ in range(self.field_size)]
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
                if self.field[cell_pos_x * self.cell_size+ i][cell_pos_y * self.cell_size + j].value == value:
                    return False
        return True
    
class SudokuSolver:
    sudoku: Sudoku

    def __init__(self, sudoku: Sudoku):
        self.sudoku = sudoku
    

    def solve(self):
        changed = True
        depth = 0
        while(changed):
            print(depth)
            self.set_singles()
            print(self.sudoku)
            changed = self.remove_all_possibilities()
            depth += 1
    
    def set_singles(self):
        for x in range(self.sudoku.field_size):
            for y in range(self.sudoku.field_size):
                entry = self.sudoku.field[x][y]
                if entry.value != -1:
                    continue
                if _is_single_bit(entry.possibilities):
                    entry.value = entry.possibilities.bit_length()
    
    def remove_all_possibilities(self):
        changed = False
        for x in range(self.sudoku.field_size):
            for y in range(self.sudoku.field_size):
                if self.sudoku.field[x][y].value != -1:
                    continue
                if self.remove_possibilities(x, y):
                    changed = True
        return changed

    def remove_possibilities(self, x:int, y:int):
        impossibles = set()
        for i in range(self.sudoku.field_size):
            impossibles.add(self.sudoku.field[x][i].value)
            impossibles.add(self.sudoku.field[i][y].value)
        
        cell_pos_x = x //self.sudoku.cell_size
        cell_pos_y = y //self.sudoku.cell_size
        for i in range(self.sudoku.cell_size):
            for j in range(self.sudoku.cell_size):
                impossibles.add(self.sudoku.field[cell_pos_x * self.sudoku.cell_size + i][cell_pos_y * self.sudoku.cell_size + j].value)
        
        if -1 in impossibles:
            impossibles.remove(-1)
        
        remove_mask = 0
        for digit in impossibles:
           remove_mask |= (1 << (digit - 1))
        before = self.sudoku.field[x][y].possibilities        
        self.sudoku.field[x][y].possibilities &= ~remove_mask
        changed = before != self.sudoku.field[x][y].possibilities
        if changed:
            print(x,y,impossibles)
        return changed

def _is_single_bit(mask: int) -> bool:
        return mask != 0 and (mask & (mask - 1)) == 0
    
if __name__ == "__main__":
    #game = Sudoku("5 3 -1 -1 7 -1 -1 -1 -1 6 -1 -1 1 9 5 -1 -1 -1 -1 9 8 -1 -1 -1 -1 6 -1 8 -1 -1 -1 6 -1 -1 -1 3 4 -1 -1 8 -1 3 -1 -1 1 7 -1 -1 -1 2 -1 -1 -1 6 -1 6 -1 -1 -1 -1 2 8 -1 -1 -1 -1 4 1 9 -1 -1 5 -1 -1 -1 -1 8 -1 -1 7 9")
    #game = Sudoku("-1 -1 -1 2 6 -1 7 -1 1 6 8 -1 -1 7 -1 -1 9 -1 1 9 -1 -1 -1 4 5 -1 -1 8 2 -1 1 -1 -1 -1 4 -1 -1 -1 4 6 -1 2 9 -1 -1 -1 5 -1 -1 -1 3 -1 2 8 -1 -1 9 3 -1 -1 -1 7 4 -1 4 -1 -1 5 -1 -1 3 6 7 -1 3 -1 1 8 -1 -1 -1")
    game = Sudoku("-1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 3 -1 8 5 -1 -1 1 -1 2 -1 -1 -1 -1 -1 -1 -1 5 -1 7 -1 -1 -1 -1 -1 4 -1 -1 -1 1 -1 -1 -1 9 -1 -1 -1 -1 -1 -1 -1 5 -1 -1 -1 -1 -1 -1 7 3 -1 -1 2 -1 1 -1 -1 -1 -1 -1 -1 -1 -1 4 -1 -1 -1 9")
    
    print(game)
    solver = SudokuSolver(game)
    inp = input("X, Y, Val: ").split(" ")
    while(inp[0] != ""):
        x, y, value = inp
        print(game.place(int(x), int(y), int(value)))
        print(game)
        inp = input("X, Y, Val: ").split(" ")
    
    solver.solve()
    print(game)



