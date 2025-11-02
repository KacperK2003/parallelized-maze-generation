from generator import Generator
from cell import Cell

class Maze:
    def __init__(self, rows: int, columns: int, generator: Generator):
        self.rows = rows
        self.columns = columns
        self.grid = [[Cell(x, y) for x in range(columns)] for y in range(rows)]

        self.generator = generator

    def generate_maze(self):
        self.generator(self)

    def reset_maze(self):
        for row in self.grid:
            for cell in row:
                cell.reset_cell()
                