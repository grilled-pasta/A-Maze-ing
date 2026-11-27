from enum import Enum

from config import Config


class MazeCell:
    def __init__(
        self,
        north: bool = False,
        east: bool = False,
        south: bool = False,
        west: bool = False,
        is_letter: bool = False,
    ):
        self.north = north
        self.east = east
        self.south = south
        self.west = west


class Direction(Enum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3


class Maze:
    def __init__(self, config: Config):
        """Creates an empty maze with the given config"""
        self.config = config
        self.grid = [[MazeCell()] * config.width] * config.height
        self.solution: list[Direction] = []

    def width(self) -> int:
        return self.config.width

    def height(self) -> int:
        return self.config.height

    def test(self):
        self.grid[3][4].north = True
        self.solution.append(Direction.NORTH)
