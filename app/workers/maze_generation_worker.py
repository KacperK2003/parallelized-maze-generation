# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtCore import QObject, pyqtSignal

import time
from typing import Type

from app.models.maze import Maze
from app.models.generator import Generator

class MazeGenerationWorker(QObject):
    cell_updated = pyqtSignal(int, int)
    finished = pyqtSignal(float)

    def __init__(self, maze: Maze, generator_class: Type[Generator], parent=None):
        super().__init__(parent)
        self._maze = maze
        self._generator_class = generator_class

    def run(self):
        generator = self._generator_class(lambda x, y: self.cell_updated.emit(x, y))
        start = time.time()
        self._maze.generate_maze(generator)
        end = time.time()
        self.finished.emit(end - start)