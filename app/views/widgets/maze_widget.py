from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtGui import QPainter, QBrush, QPixmap

class MazeWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        vbox = QVBoxLayout()

        label = QLabel()

        canvas = QPixmap(720, 720)
        canvas.fill(Qt.GlobalColor.black)

        label.setPixmap(canvas)

        vbox.addWidget(label)
        self.setLayout(vbox)