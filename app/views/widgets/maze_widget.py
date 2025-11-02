from PyQt6.QtCore import QSize, Qt, QRect
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtGui import QPainter, QPen, QPixmap

from app.viewmodels.widgets.maze_viewmodel import MazeViewModel
from app.models.maze import Maze

class MazeWidget(QWidget):
    def __init__(self, maze_widget_size: QSize, maze_cell_size: QSize, parent=None):
        super().__init__(parent)
        self.maze_widget_size = maze_widget_size
        self.maze_cell_size = maze_cell_size
        self._viewmodel = MazeViewModel(int(maze_widget_size.width() / maze_cell_size.width()),
                                        int(maze_widget_size.height() / maze_cell_size.height()))
        #self._viewmodel.maze_updated.connect(self.update_canvas)

        self.init_ui()

        self._viewmodel.cell_updated.connect(self.update_cell)

        #self._viewmodel.update_maze()

    def init_ui(self):
        self.vbox = QVBoxLayout()
        self.vbox.setContentsMargins(0, 0, 0, 0)
        self.vbox.setSpacing(0)

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.label.setContentsMargins(0, 0, 0, 0)

        self.canvas = QPixmap(self.maze_widget_size)
        self.canvas.fill(Qt.GlobalColor.black)
        self.label.setPixmap(self.canvas)

        self.vbox.addWidget(self.label)
        self.setLayout(self.vbox)

    def update_cell(self, x: int, y: int):
        with QPainter(self.canvas) as painter:
            painter.setPen(Qt.GlobalColor.white)
            cell_w, cell_h = self.maze_cell_size.width(), self.maze_cell_size.height()
            painter.drawRect(x * cell_w, y * cell_h, cell_w, cell_h)
        self.label.setPixmap(self.canvas)


'''
    def update_canvas(self, maze: Maze):
        for row in maze.grid:
            for cell in row:
                self.update_cell(cell.x, cell.y)

    def update_cell(self, x: int, y: int):
        cell_width = self.maze_cell_size.width()
        cell_heigt = self.maze_cell_size.height()
        rect = QRect(x * cell_width, y * cell_heigt, cell_width, cell_heigt)

        painter = QPainter(self.label.pixmap())
        pen = QPen()
        pen.setWidth(3)
        pen.setColor(Qt.GlobalColor.white)
        painter.setPen(pen)
        painter.drawRect(rect)
        painter.end()

    def paintEvent(self, event):
        if self._maze is None:
            return

        painter = QPainter(self)
        painter.fillRect(self.rect(), Qt.GlobalColor.black)

        pen = QPen(Qt.GlobalColor.white, 2)
        painter.setPen(pen)

        cell_width, cell_height = self.maze_cell_size.width(), self.maze_cell_size.height()
        for row in self._maze.grid:
            for cell in row:
                rect = QRect(cell.x * cell_width, 
                             cell.y * cell_height, 
                             cell_width, cell_height)
                painter.drawRect(rect)
        painter.end()'''