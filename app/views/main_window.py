from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QMainWindow, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QWidget

from app.viewmodels.main_window_viewmodel import MainWindowViewModel

from app.views.widgets.menu_widget import MenuWidget
from app.views.widgets.maze_widget import MazeWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        TITLE = 'Parallelized Maze Generation'
        WINDOW_SIZE = QSize(1024, 720)
        MAZE_WIDGET_SIZE = QSize(700, 700)
        MAZE_CELL_SIZE = QSize(10, 10)

        self.setWindowTitle(TITLE)
        self.setFixedSize(WINDOW_SIZE)
        
        center_widget = QWidget()
        self.setCentralWidget(center_widget)

        hbox = QHBoxLayout(center_widget)
 
        self._viewmodel = MainWindowViewModel(MAZE_WIDGET_SIZE, MAZE_CELL_SIZE)

        hbox.addWidget(MazeWidget(self._viewmodel.maze_viewmodel, MAZE_WIDGET_SIZE, MAZE_CELL_SIZE))
        hbox.addWidget(MenuWidget(self._viewmodel.menu_viewmodel))