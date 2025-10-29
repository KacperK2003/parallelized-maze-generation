from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QMainWindow, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QWidget

from app.views.widgets.menu_widget import MenuWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Parallelized Maze Generation')
        self.setFixedSize(QSize(1024, 720))
        
        center_widget = QWidget()
        self.setCentralWidget(center_widget)

        hbox = QHBoxLayout(center_widget)
        hbox.addWidget(QLabel('test'))
        hbox.addWidget(MenuWidget())

        
        