# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtCore import QObject, QThread, pyqtSignal

from app.models.maze import Maze
from app.models.binary_tree_generator import BinaryTreeGenerator
from app.models.multiprocessed_binary_tree_generator import MultiprocessedBinaryTreeGenerator
from app.models.multithreaded_binary_tree_generator import MultithreadedBinaryTreeGenerator

from app.workers.maze_generation_worker import MazeGenerationWorker

class MazeViewModel(QObject):
    cell_updated = pyqtSignal(int, int)
    generation_started = pyqtSignal()
    generation_finished = pyqtSignal(float)

    generate_sequential = pyqtSignal()
    generate_multiprocessed = pyqtSignal()
    generate_multithreaded = pyqtSignal()

    def __init__(self, rows: int, columns: int, parent=None):
        super().__init__(parent)
        self._maze = Maze(rows, columns)
        self._thread = None

        self.generate_sequential.connect(self.on_generate_sequential)
        self.generate_multiprocessed.connect(self.on_generate_multiprocessed)
        self.generate_multithreaded.connect(self.on_generate_multithreaded)

    def get_cell(self, x: int, y: int):
        return self._maze.grid[y][x]
    
    def on_generate_sequential(self):
        self._maze.reset_maze()
        self.generation_started.emit()

        self._thread = QThread()
        self._worker = MazeGenerationWorker(self._maze, BinaryTreeGenerator)
        self._worker.moveToThread(self._thread)

        self._thread.started.connect(self._worker.run)
        self._worker.cell_updated.connect(self.cell_updated.emit)
        self._worker.finished.connect(self.on_generation_finished)
        self._worker.finished.connect(self._thread.quit)
        self._worker.finished.connect(self._worker.deleteLater)
        self._thread.finished.connect(self._thread.deleteLater)

        self._thread.start()

    def on_generate_multiprocessed(self):
        self._maze.reset_maze()
        self.generation_started.emit()

        self._thread = QThread()
        self._worker = MazeGenerationWorker(self._maze, MultiprocessedBinaryTreeGenerator)
        self._worker.moveToThread(self._thread)

        self._thread.started.connect(self._worker.run)
        self._worker.cell_updated.connect(self.cell_updated.emit)
        self._worker.finished.connect(self.on_generation_finished)
        self._worker.finished.connect(self._thread.quit)
        self._worker.finished.connect(self._worker.deleteLater)
        self._thread.finished.connect(self._thread.deleteLater)

        self._thread.start()

    def on_generate_multithreaded(self):
        self._maze.reset_maze()
        self.generation_started.emit()

        self._thread = QThread()
        self._worker = MazeGenerationWorker(self._maze, MultithreadedBinaryTreeGenerator)
        self._worker.moveToThread(self._thread)

        self._thread.started.connect(self._worker.run)
        self._worker.cell_updated.connect(self.cell_updated.emit)
        self._worker.finished.connect(self.on_generation_finished)
        self._worker.finished.connect(self._thread.quit)
        self._worker.finished.connect(self._worker.deleteLater)
        self._thread.finished.connect(self._thread.deleteLater)

        self._thread.start()

    def on_generation_finished(self, time: float):
        self.generation_finished.emit(time)
        if self._thread and self._thread.isRunning():
            self._thread.quit()
            self._thread.wait()
        self._thread = None