from enum import Enum

class Cell:
    class Direction(Enum):
        NORTH = (0, -1)
        SOUTH = (0, 1)
        EAST = (1, 0)
        WEST = (-1, 0)

        @property
        def opposite(self):
            if self == Cell.Direction.NORTH: return Cell.Direction.SOUTH
            if self == Cell.Direction.SOUTH: return Cell.Direction.NORTH
            if self == Cell.Direction.EAST: return Cell.Direction.WEST
            if self == Cell.Direction.WEST: return Cell.Direction.EAST


    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.visited = False

        self.walls = {
            Cell.Direction.NORTH: True,
            Cell.Direction.SOUTH: True,
            Cell.Direction.EAST: True,
            Cell.Direction.WEST: True
        }

    def remove_wall(self, direction: Direction):
        self.walls[direction] = False

    def reset_cell(self):
        self.visited = False
        for dir in self.walls:
            self.walls[dir] = True