from PyQt6.QtCore import QObject, pyqtSignal

from app.models.maze import Maze

class MazeViewModel(QObject):
    #maze_updated = pyqtSignal(Maze)
    cell_updated = pyqtSignal(int, int)

    def __init__(self, rows: int, columns: int, parent=None):
        super().__init__(parent)
        self._maze = Maze(rows, columns)

    #def update_maze(self):
     #   self.maze_updated.emit(self._maze)
    
    def update_cell(self, x, y):
        self.cell_updated.emit(x, y)
