from PyQt6.QtCore import QObject, pyqtSignal

class MenuViewModel(QObject):
    generate_sequential = pyqtSignal()
    generate_parallel = pyqtSignal()

    generation_finished = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)

    def on_generate_sequential_clicked(self):
        self.generate_sequential.emit()

    def on_generate_parallel_clicked(self):
        self.generate_parallel.emit()