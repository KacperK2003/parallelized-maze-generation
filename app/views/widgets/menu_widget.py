from PyQt6.QtWidgets import QPushButton, QVBoxLayout, QWidget

class MenuWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        vbox = QVBoxLayout()
        vbox.addWidget(QPushButton('Generuj sekwencyjnie'))
        vbox.addWidget(QPushButton('Generuj równolegle'))
        self.setLayout(vbox)