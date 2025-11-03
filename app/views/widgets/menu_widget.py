from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QPushButton, QVBoxLayout, QWidget

from app.viewmodels.widgets.menu_viewmodel import MenuViewModel

class MenuWidget(QWidget):
    def __init__(self, viewmodel: MenuViewModel, parent=None):
        super().__init__(parent)

        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.gen_sequence_button = QPushButton('Generuj sekwencyjnie')
        self.gen_sequence_button.setFixedSize(QSize(200, 50))
        self.gen_parallel_button = QPushButton('Generuj równolegle')
        self.gen_parallel_button.setFixedSize(QSize(200, 50))

        vbox.addWidget(self.gen_sequence_button)
        vbox.addWidget(self.gen_parallel_button)
        self.setLayout(vbox)

        self._viewmodel = viewmodel
        self.gen_sequence_button.clicked.connect(self._viewmodel.on_generate_sequential_clicked)
        self.gen_sequence_button.clicked.connect(self.disable_widgets)
        self.gen_parallel_button.clicked.connect(self._viewmodel.on_generate_parallel_clicked)
        self.gen_parallel_button.clicked.connect(self.disable_widgets)

        self._viewmodel.generation_finished.connect(self.enable_widgets)

    def disable_widgets(self):
        self.gen_sequence_button.setDisabled(True)
        self.gen_parallel_button.setDisabled(True)

    def enable_widgets(self):
        self.gen_sequence_button.setDisabled(False)
        self.gen_parallel_button.setDisabled(False)