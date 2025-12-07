# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QPushButton, QVBoxLayout, QWidget, QLabel

from app.viewmodels.widgets.menu_viewmodel import MenuViewModel

class MenuWidget(QWidget):
    def __init__(self, viewmodel: MenuViewModel, parent=None):
        super().__init__(parent)

        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.gen_sequence_button = QPushButton('Generuj sekwencyjnie')
        self.gen_sequence_button.setFixedSize(QSize(250, 50))
        self.gen_multiprocessed_button = QPushButton('Generuj równolegle (wieloprocesowo)')
        self.gen_multiprocessed_button.setFixedSize(QSize(250, 50))
        self.gen_multithreaded_button = QPushButton('Generuj równolegle (wielowątkowo)')
        self.gen_multithreaded_button.setFixedSize(QSize(250, 50))
        self.time_label = QLabel()
        self.time_label.setFixedSize(QSize(250, 50))
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setText('Czas: ...s')
        
        vbox.addWidget(self.gen_sequence_button)
        vbox.addWidget(self.gen_multiprocessed_button)
        vbox.addWidget(self.gen_multithreaded_button)
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self._viewmodel = viewmodel
        self.gen_sequence_button.clicked.connect(self._viewmodel.on_generate_sequential_clicked)
        self.gen_sequence_button.clicked.connect(self.disable_widgets)
        self.gen_multiprocessed_button.clicked.connect(self._viewmodel.on_generate_multiprocessed_clicked)
        self.gen_multiprocessed_button.clicked.connect(self.disable_widgets)
        self.gen_multithreaded_button.clicked.connect(self._viewmodel.on_generate_multithreaded_clicked)
        self.gen_multithreaded_button.clicked.connect(self.disable_widgets)

        self._viewmodel.generation_finished.connect(self.enable_widgets)
        self._viewmodel.generation_finished.connect(self.set_time)

    def disable_widgets(self):
        self.time_label.setText('Trwa pomiar...')
        self.gen_sequence_button.setDisabled(True)
        self.gen_multiprocessed_button.setDisabled(True)
        self.gen_multithreaded_button.setDisabled(True)

    def enable_widgets(self):
        self.gen_sequence_button.setDisabled(False)
        self.gen_multiprocessed_button.setDisabled(False)
        self.gen_multithreaded_button.setDisabled(False)

    def set_time(self, time: float):
        self.time_label.setText('Czas: ' + str(round(time, 2)) + 's')
