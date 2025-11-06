from PyQt6.QtCore import QObject, QThread, pyqtSignal

from app.models.maze import Maze
from app.models.binary_tree_generator import BinaryTreeGenerator
from app.models.parallel_binary_tree_generator import ParallelBinaryTreeGenerator

from app.workers.maze_generation_worker import MazeGenerationWorker

class MazeViewModel(QObject):
    cell_updated = pyqtSignal(int, int)
    generation_started = pyqtSignal()
    generation_finished = pyqtSignal()

    generate_sequential = pyqtSignal()
    generate_parallel = pyqtSignal()

    def __init__(self, rows: int, columns: int, parent=None):
        super().__init__(parent)
        self._maze = Maze(rows, columns)
        self._thread = None

        self.generate_sequential.connect(self.on_generate_sequential)
        self.generate_parallel.connect(self.on_generate_parallel)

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

    def on_generate_parallel(self):
        self._maze.reset_maze()
        self.generation_started.emit()

        self._thread = QThread()
        self._worker = MazeGenerationWorker(self._maze, ParallelBinaryTreeGenerator)
        self._worker.moveToThread(self._thread)

        self._thread.started.connect(self._worker.run)
        self._worker.cell_updated.connect(self.cell_updated.emit)
        self._worker.finished.connect(self.on_generation_finished)
        self._worker.finished.connect(self._thread.quit)
        self._worker.finished.connect(self._worker.deleteLater)
        self._thread.finished.connect(self._thread.deleteLater)

        self._thread.start()

    """def on_generation_finished(self):
        self.generation_finished.emit()
        #self._thread = None #Psuje QThread: Destroyed while thread '' is still running"""
    def on_generation_finished(self):
        self.generation_finished.emit()
        if self._thread and self._thread.isRunning():
            self._thread.quit()
            self._thread.wait()
        self._thread = None