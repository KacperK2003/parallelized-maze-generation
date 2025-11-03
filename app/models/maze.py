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
                
    def get_cells_south_neighbor(self, cell: Cell):
        x = cell.x
        y = cell.y

        if y >= self.rows - 1:
            return None
        
        #return self.grid[x][y + 1]
        return self.grid[y + 1][x]
    
    def get_cells_east_neighbor(self, cell: Cell):
        x = cell.x
        y = cell.y

        if x >= self.columns - 1:
            return None
        
        #return self.grid[x + 1][y]
        return self.grid[y][x + 1]