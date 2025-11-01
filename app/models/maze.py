from generator import Generator

class Maze:
    def __init__(self, rows: int, columns: int, generator: Generator):
        self.rows = rows
        self.columns = columns
        self.generator = generator

        self.data = self.generate_maze()

    def generate_maze(self):
        return self.generator.generate(self.rows, self.columns)