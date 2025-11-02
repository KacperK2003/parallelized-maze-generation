from abc import ABC, abstractmethod

from maze import Maze

class Generator(ABC):
    @abstractmethod
    def generate(maze: Maze):
        raise NotImplementedError()