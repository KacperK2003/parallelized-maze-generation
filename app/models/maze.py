# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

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
        
        return self.grid[y + 1][x]
    
    def get_cells_east_neighbor(self, cell: Cell):
        x = cell.x
        y = cell.y

        if x >= self.columns - 1:
            return None
        
        return self.grid[y][x + 1]