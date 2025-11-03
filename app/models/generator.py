from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.maze import Maze

class Generator(ABC):
    @abstractmethod
    def generate(self, maze: Maze):
        raise NotImplementedError()