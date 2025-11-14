# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

import concurrent.futures
import random as rnd
import time

from app.models.generator import Generator
from app.globals import NUM_OF_THREADS, ANIMATION_SYNC_TIME

class MultithreadedBinaryTreeGenerator(Generator):
    def __init__(self, on_cell_updated_callback=None):
        super().__init__()
        self.on_cell_updated_callback = on_cell_updated_callback

    def generate(self, maze):
        rows_per_thread = maze.rows // NUM_OF_THREADS
        sections = []

        for i in range(NUM_OF_THREADS):
            start_row = i * rows_per_thread
            end_row = (i + 1) * rows_per_thread if i < NUM_OF_THREADS - 1 else maze.rows
            sections.append((start_row, end_row))

        with concurrent.futures.ThreadPoolExecutor(max_workers=NUM_OF_THREADS) as executor:
            futures = [executor.submit(self._process_section, maze, start, end)
                       for start, end in sections]
            for _ in concurrent.futures.as_completed(futures):
                pass

    def _process_section(self, maze, start_row, end_row):
        for y in range(start_row, end_row + 1):
            for cell in maze.grid[y]:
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

                if neighbors:
                    neighbor, direction = rnd.choice(neighbors)
                    neighbor.remove_wall(direction.opposite)
                    cell.remove_wall(direction)

                    if self.on_cell_updated_callback:
                        self.on_cell_updated_callback(cell.x, cell.y)

                # For GIL to free main thread and synchronization with animation.
                time.sleep(ANIMATION_SYNC_TIME)