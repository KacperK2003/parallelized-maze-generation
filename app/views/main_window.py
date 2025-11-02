from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QMainWindow, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QWidget

from app.views.widgets.menu_widget import MenuWidget
from app.views.widgets.maze_widget import MazeWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        TITLE = 'Parallelized Maze Generation'
        WINDOW_SIZE = QSize(1024, 720)
        MAZE_WIDGET_SIZE = QSize(720, 720)
        MAZE_CELL_SIZE = QSize(10, 10)

        self.setWindowTitle(TITLE)
        self.setFixedSize(WINDOW_SIZE)
        
        center_widget = QWidget()
        self.setCentralWidget(center_widget)

        hbox = QHBoxLayout(center_widget)
        hbox.addWidget(MazeWidget(MAZE_WIDGET_SIZE, MAZE_CELL_SIZE))
        hbox.addWidget(MenuWidget())