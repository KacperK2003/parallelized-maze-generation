# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtCore import QObject, QSize

from app.viewmodels.widgets.menu_viewmodel import MenuViewModel
from app.viewmodels.widgets.maze_viewmodel import MazeViewModel

class MainWindowViewModel(QObject):
    def __init__(self, maze_widget_size: QSize, maze_cell_size: QSize, parent=None):
        super().__init__(parent)

        columns = maze_widget_size.width() // maze_cell_size.width()
        rows = maze_widget_size.height() // maze_cell_size.height()

        self.menu_viewmodel = MenuViewModel()
        self.maze_viewmodel = MazeViewModel(rows, columns)

        self.menu_viewmodel.generate_sequential.connect(self.on_generate_sequential)
        self.menu_viewmodel.generate_multiprocessed.connect(self.on_generate_multiprocessed)
        self.menu_viewmodel.generate_multithreaded.connect(self.on_generate_multithreaded)

        self.maze_viewmodel.generation_finished.connect(self.on_generation_finished)
        
    def on_generate_sequential(self):
        self.maze_viewmodel.generate_sequential.emit()

    def on_generate_multiprocessed(self):
        self.maze_viewmodel.generate_multiprocessed.emit()

    def on_generate_multithreaded(self):
        self.maze_viewmodel.generate_multithreaded.emit()

    def on_generation_finished(self, time: float):
        self.menu_viewmodel.generation_finished.emit(time)