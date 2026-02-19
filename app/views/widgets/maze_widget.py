# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtGui import QPainter, QPen, QPixmap

from app.viewmodels.widgets.maze_viewmodel import MazeViewModel

class MazeWidget(QWidget):
    def __init__(self, viewmodel: MazeViewModel, maze_widget_size: QSize, maze_cell_size: QSize, parent=None):
        super().__init__(parent)
        self._viewmodel = viewmodel
        self.maze_widget_size = maze_widget_size
        self.maze_cell_size = maze_cell_size

        self.vbox = None
        self.label = None
        self.canvas = None

        self.init_ui()

        self._viewmodel.generation_started.connect(self.clear_canvas)
        self._viewmodel.cell_updated.connect(self.update_cell)

    def init_ui(self):
        self.vbox = QVBoxLayout()
        self.vbox.setContentsMargins(0, 0, 0, 0)
        self.vbox.setSpacing(0)

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.label.setContentsMargins(0, 0, 0, 0)

        self.canvas = QPixmap(self.maze_widget_size)
        self.clear_canvas()
        self.label.setPixmap(self.canvas)

        self.vbox.addWidget(self.label)
        self.setLayout(self.vbox)

    def update_cell(self, x: int, y: int):
        cell = self._viewmodel.get_cell(x, y)
        cell_w, cell_h = self.maze_cell_size.width(), self.maze_cell_size.height()
        x0, y0 = x * cell_w, y * cell_h
        x1, y1 = x0 + cell_w - 1, y0 + cell_h - 1

        with QPainter(self.canvas) as painter:
            black_pen = QPen(Qt.GlobalColor.black)
            black_pen.setWidth(1)

            painter.setPen(black_pen)
            painter.drawLine(x0, y0, x1, y0)

            white_pen = QPen(Qt.GlobalColor.white)
            white_pen.setWidth(1)
            painter.setPen(white_pen)

            if cell.walls[cell.Direction.NORTH]:
                painter.drawLine(x0, y0, x1, y0)
            if cell.walls[cell.Direction.SOUTH]:
                painter.drawLine(x0, y1, x1, y1)
            if cell.walls[cell.Direction.WEST]:
                painter.drawLine(x0, y0, x0, y1)
            if cell.walls[cell.Direction.EAST]:
                painter.drawLine(x1, y0, x1, y1)

        self.label.setPixmap(self.canvas)

    def clear_canvas(self):
        self.canvas.fill(Qt.GlobalColor.black)