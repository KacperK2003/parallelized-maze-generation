from app.models.generator import Generator
from app.models.maze import Maze

class BinaryTreeGenerator(Generator):
    def __init__(self):
        super().__init__()

    def generate(self, maze: Maze):
        print('Generowanie labiryntu')