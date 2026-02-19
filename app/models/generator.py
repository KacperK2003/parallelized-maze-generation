# Parallelized Maze Generation
# Copyright (C) 2025 Kacper Kozłowski
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# See the LICENSE file in the project root for full details.

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.maze import Maze

class Generator(ABC):
    def __init__(self, on_cell_updated_callback=None):
        self.on_cell_updated_callback = on_cell_updated_callback

    @abstractmethod
    def generate(self, maze: Maze):
        raise NotImplementedError()