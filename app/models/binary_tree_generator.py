# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

import random as rnd
import time

from app.models.generator import Generator
from app.models.maze import Maze

from app.globals import ANIMATION_SYNC_TIME

class BinaryTreeGenerator(Generator):
    def __init__(self, on_cell_updated_callback=None):
        super().__init__()
        self.on_cell_updated_callback = on_cell_updated_callback

    def generate(self, maze: Maze):
        for row in maze.grid:
            for cell in row:
                if cell.x >= maze.columns - 1 and cell.y >= maze.rows - 1:
                    if self.on_cell_updated_callback:
                        self.on_cell_updated_callback(cell.x, cell.y)

                neighbors = []

                south = (maze.get_cells_south_neighbor(cell), cell.Direction.SOUTH)
                east = (maze.get_cells_east_neighbor(cell), cell.Direction.EAST)

                if south[0]:
                    neighbors.append(south)
                if east[0]:
                    neighbors.append(east)

                if len(neighbors) > 0:
                    neighbor, direction = rnd.choice(neighbors)
                    neighbor.remove_wall(direction.opposite)
                    cell.remove_wall(direction)
                    if self.on_cell_updated_callback:
                        self.on_cell_updated_callback(cell.x, cell.y)

                # For GIL to free main thread and synchronization with animation.
                time.sleep(ANIMATION_SYNC_TIME)