# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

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