from PyQt6.QtCore import QObject, QSize

from app.viewmodels.widgets.menu_viewmodel import MenuViewModel
from app.viewmodels.widgets.maze_viewmodel import MazeViewModel

class MainWindowViewModel(QObject):
    def __init__(self, maze_widget_size: QSize, maze_cell_size: QSize, parent=None):
        super().__init__(parent)

        columns = int(maze_widget_size.width() / maze_cell_size.width())
        rows = int(maze_widget_size.height() / maze_cell_size.height())

        self.menu_viewmodel = MenuViewModel()
        self.maze_viewmodel = MazeViewModel(rows, columns)

        self.menu_viewmodel.generate_sequential.connect(self.on_generate_sequential)
        self.menu_viewmodel.generate_parallel.connect(self.on_generate_parallel)

        self.maze_viewmodel.generation_finished.connect(self.on_generation_finished)
        
    def on_generate_sequential(self):
        self.maze_viewmodel.generate_sequential.emit()

    def on_generate_parallel(self):
        self.maze_viewmodel.generate_parallel.emit()

    def on_generation_finished(self):
        self.menu_viewmodel.generation_finished.emit()