from PyQt6.QtCore import QObject, pyqtSignal
from app.models.maze import Maze
from app.models.binary_tree_generator import BinaryTreeGenerator

class MazeGenerationWorker(QObject):
    cell_updated = pyqtSignal(int, int)
    finished = pyqtSignal()

    def __init__(self, maze: Maze, generator_cls, parent=None):
        super().__init__(parent)
        self._maze = maze
        self._generator_cls = generator_cls
        self._abort = False  # na przyszłość, żeby można było zatrzymać generację

    def run(self):
        """Funkcja uruchamiana w osobnym wątku."""
        generator = self._generator_cls(lambda x, y: self.cell_updated.emit(x, y))
        self._maze.generate_maze(generator)
        self.finished.emit()

    def stop(self):
        """Można dodać mechanizm zatrzymania generacji."""
        self._abort = True