import tkinter as tk

import typing

if typing.TYPE_CHECKING:
    from sudoku import Sudoku


class SudokuUI:
    CELL_SIZE = 50
    GRID_SIZE = 9

    def __init__(self, sudoku: Sudoku):
        self.sudoku = sudoku

        self.selected_row = -1
        self.selected_col = -1

        self.root = tk.Tk()
        self.root.title("Sudoku")

        self.canvas = self.create_canvas()
        self.board: list[list[int]] = []
        self.cell_text_ids = self.create_board()
        self.highlighted_cell_id = None

        self.canvas.bind(
            "<Button-1>",
            self.on_click
        )
        self.root.bind(
            "<Key>",
            self.on_key
        )

    def create_canvas(self):
        canvas = tk.Canvas(
            self.root,
            width=self.CELL_SIZE * self.GRID_SIZE,
            height=self.CELL_SIZE * self.GRID_SIZE,
            bg="white"
        )
        for i in range(10):
            width = 3 if i % 3 == 0 else 1

            canvas.create_line(
                0,
                i * self.CELL_SIZE,
                self.GRID_SIZE * self.CELL_SIZE,
                i * self.CELL_SIZE,
                width=width,
                tags="grid_line"
            )

        for i in range(10):
            width = 3 if i % 3 == 0 else 1

            canvas.create_line(
                i * self.CELL_SIZE,
                0,
                i * self.CELL_SIZE,
                self.GRID_SIZE * self.CELL_SIZE,
                width=width,
                tags="grid_line"
            )
        canvas.pack()
        return canvas

    def create_board(self):
        cell_text_ids = []
        for row in range(9):
            current_row = []
            for col in range(9):
                value = self.sudoku.get_value(row, col)
                text = value
                if value == -1:
                    text = ""
                text_id = self.canvas.create_text(
                    col * self.CELL_SIZE + self.CELL_SIZE // 2,
                    row * self.CELL_SIZE + self.CELL_SIZE // 2,
                    text=text,
                    font=("Arial", 20),
                    tags="cell_text"
                )
                cell_text_ids.append(text_id)
                current_row.append(value)
            self.board.append(current_row)
        return cell_text_ids

    def on_click(self, event):
        col = event.x // self.CELL_SIZE
        row = event.y // self.CELL_SIZE

        if 0 <= row < 9 and 0 <= col < 9:
            self.selected_row = row
            self.selected_col = col

        if self.highlighted_cell_id is not None:
            self.canvas.delete(self.highlighted_cell_id)
        self.highlighted_cell_id = self.canvas.create_rectangle(
            self.selected_col * self.CELL_SIZE,
            self.selected_row * self.CELL_SIZE,
            (self.selected_col + 1) * self.CELL_SIZE,
            (self.selected_row + 1) * self.CELL_SIZE,
            outline="blue",
            width=2,
            tags="cell_highlight"
        )

    def on_key(self, event):
        if self.selected_row == -1 or self.selected_col == -1:
            return

        value = None

        if event.char.isdigit() and 1 <= int(event.char) <= 9:
            value = int(event.char)
        elif event.keysym == "BackSpace":
            value = -1

        if not value:
            return

        if self.sudoku.place(self.selected_row, self.selected_col, value):
            self.update_cell(self.selected_row, self.selected_col, value)
        else:
            self.flash_error(self.selected_row, self.selected_col)

    def flash_error(self, row, col):
        colors = [
            "#ff0000",
            "#ff3333",
            "#ff6666",
            "#ff9999",
            "#ffcccc",
            "#ffffff"
        ]

        rect = self.canvas.create_rectangle(
            col * self.CELL_SIZE,
            row * self.CELL_SIZE,
            (col + 1) * self.CELL_SIZE,
            (row + 1) * self.CELL_SIZE,
            fill="red",
            tags="error_flash"
        )
        self.canvas.lower(rect, "grid_line")

        def step(i):
            if i >= len(colors):
                self.canvas.delete(rect)
                return

            self.canvas.itemconfig(rect, fill=colors[i])
            self.root.after(100, lambda: step(i + 1))

        step(0)

    def update_cell(self, row: int, col: int, value: int):
        self.sudoku.place(row, col, value)
        new_value = self.sudoku.get_value(row, col)
        if new_value != -1:
            self.canvas.itemconfig(
                self.cell_text_ids[row * 9 + col],
                text=str(new_value)
            )
            if self.sudoku.is_filled():
                self.canvas.create_text(
                    4.5 * self.CELL_SIZE,
                    4.5 * self.CELL_SIZE,
                    text="Solved!",
                    font=("Arial", 30),
                    fill="green",
                    tags="solved_text"
                )
        else:
            self.canvas.itemconfig(
                self.cell_text_ids[row * 9 + col],
                text=""
            )

    def run(self):
        self.root.mainloop()
