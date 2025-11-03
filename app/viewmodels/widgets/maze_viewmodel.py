from PyQt6.QtCore import QObject, pyqtSignal

from app.models.maze import Maze
from app.models.binary_tree_generator import BinaryTreeGenerator

class MazeViewModel(QObject):
    cell_updated = pyqtSignal(int, int)
    generation_started = pyqtSignal()

    generate_sequential = pyqtSignal()
    generate_parallel = pyqtSignal()

    def __init__(self, rows: int, columns: int, parent=None):
        super().__init__(parent)
        self._maze = Maze(rows, columns)

        self.generate_sequential.connect(self.on_generate_sequential)
        self.generate_parallel.connect(self.on_generate_parallel)

    def get_cell(self, x: int, y: int):
        return self._maze.grid[y][x]
    
    def on_generate_sequential(self):
        self._maze.reset_maze()
        self.generation_started.emit()
        self._maze.generate_maze(BinaryTreeGenerator(lambda x, y: self.cell_updated.emit(x, y)))

    def on_generate_parallel(self):
        print('test2')

