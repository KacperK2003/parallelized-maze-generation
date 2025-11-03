from app.models.generator import Generator
from app.models.cell import Cell

class Maze:
    def __init__(self, rows: int, columns: int):
        self.rows = rows
        self.columns = columns
        self.grid = [[Cell(x, y) for x in range(columns)] for y in range(rows)]

    def generate_maze(self, generator: Generator):
        generator.generate(self)

    def reset_maze(self):
        for row in self.grid:
            for cell in row:
                cell.reset_cell()
                