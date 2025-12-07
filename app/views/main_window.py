# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QMainWindow, QHBoxLayout, QWidget

from app.viewmodels.main_window_viewmodel import MainWindowViewModel

from app.views.widgets.menu_widget import MenuWidget
from app.views.widgets.maze_widget import MazeWidget
from app.globals import TITLE, WINDOW_SIZE, MAZE_WIDGET_SIZE, MAZE_CELL_SIZE

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(TITLE)
        self.setFixedSize(WINDOW_SIZE)
        
        center_widget = QWidget()
        self.setCentralWidget(center_widget)

        hbox = QHBoxLayout(center_widget)
 
        self._viewmodel = MainWindowViewModel(MAZE_WIDGET_SIZE, MAZE_CELL_SIZE)

        hbox.addWidget(MazeWidget(self._viewmodel.maze_viewmodel, MAZE_WIDGET_SIZE, MAZE_CELL_SIZE))
        hbox.addWidget(MenuWidget(self._viewmodel.menu_viewmodel))