from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QMainWindow, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Parallelized Maze Generation')
        self.setFixedSize(QSize(1024, 720))
        button = QPushButton('Press me')
        self.setCentralWidget(button)