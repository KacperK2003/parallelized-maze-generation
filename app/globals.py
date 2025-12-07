# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtCore import QSize

TITLE = 'Parallelized Maze Generation'

NUM_OF_THREADS = 7
NUM_OF_PROCESSES = 7

#WINDOW_SIZE = QSize(1900, 920)
WINDOW_SIZE = QSize(1024, 720)
#MAZE_WIDGET_SIZE = QSize(1500, 900)
MAZE_WIDGET_SIZE = QSize(700, 700)
#MAZE_CELL_SIZE = QSize(5, 5)
MAZE_CELL_SIZE = QSize(10, 10)

ANIMATION_SYNC_TIME = 0.01