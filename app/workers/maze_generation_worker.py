from PyQt6.QtCore import QObject, pyqtSignal

import time

from app.models.maze import Maze
from app.models.generator import Generator

class MazeGenerationWorker(QObject):
    cell_updated = pyqtSignal(int, int)
    finished = pyqtSignal()

    def __init__(self, maze: Maze, generator: Generator, parent=None):
        super().__init__(parent)
        self._maze = maze
        self._generator = generator

    def run(self):
        generator = self._generator(lambda x, y: self.cell_updated.emit(x, y))
        start = time.time()
        self._maze.generate_maze(generator)
        end = time.time()
        print(end - start)
        self.finished.emit()