# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from PyQt6.QtWidgets import QApplication
from app.views.main_window import MainWindow

def main() -> int:
    app = QApplication([])

    main_window = MainWindow()
    main_window.show()

    return app.exec()

if __name__ == '__main__':
    main()