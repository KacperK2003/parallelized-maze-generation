from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QPushButton, QVBoxLayout, QWidget

class MenuWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        gen_sequence_button = QPushButton('Generuj sekwencyjnie')
        gen_sequence_button.setFixedSize(QSize(200, 50))
        gen_parallel_button = QPushButton('Generuj równolegle')
        gen_parallel_button.setFixedSize(QSize(200, 50))

        vbox.addWidget(gen_sequence_button)
        vbox.addWidget(gen_parallel_button)
        self.setLayout(vbox)