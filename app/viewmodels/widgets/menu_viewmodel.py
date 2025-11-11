from PyQt6.QtCore import QObject, pyqtSignal

class MenuViewModel(QObject):
    generate_sequential = pyqtSignal()
    generate_multiprocessed = pyqtSignal()
    generate_multithreaded = pyqtSignal()

    generation_finished = pyqtSignal(float)

    def __init__(self, parent=None):
        super().__init__(parent)

    def on_generate_sequential_clicked(self):
        self.generate_sequential.emit()

    def on_generate_multiprocessed_clicked(self):
        self.generate_multiprocessed.emit()

    def on_generate_multithreaded_clicked(self):
        self.generate_multithreaded.emit()