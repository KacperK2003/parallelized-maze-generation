from PyQt6.QtCore import QObject, pyqtSignal

from app.models.maze import Maze

class MazeViewModel(QObject):
    maze_updated = pyqtSignal(Maze)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._maze = Maze()

    
