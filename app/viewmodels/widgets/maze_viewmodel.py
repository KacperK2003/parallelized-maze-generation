from PyQt6.QtCore import QObject, pyqtSignal

from app.models.maze import Maze
from app.models.binary_tree_generator import BinaryTreeGenerator

class MazeViewModel(QObject):
    #maze_updated = pyqtSignal(Maze)
    cell_updated = pyqtSignal(int, int)

    generate_sequential = pyqtSignal()
    generate_parallel = pyqtSignal()

    def __init__(self, rows: int, columns: int, parent=None):
        super().__init__(parent)
        self._maze = Maze(rows, columns)

        self.generate_sequential.connect(self.on_generate_sequential)
        self.generate_parallel.connect(self.on_generate_parallel)

    #def update_maze(self):
     #   self.maze_updated.emit(self._maze)
    
    def on_generate_sequential(self):
        self._maze.generate_maze(BinaryTreeGenerator())

    def on_generate_parallel(self):
        print('test2')

    def update_cell(self, x, y):
        self.cell_updated.emit(x, y)
