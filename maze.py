from enum import Enum

from typing_extensions import override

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
        self.is_letter = is_letter

    @override
    def __str__(self) -> str:
        if self.is_letter:
            return "L"
        out: list[str] = []
        if self.north:
            out.append("N")
        if self.east:
            out.append("E")
        if self.south:
            out.append("S")
        if self.west:
            out.append("W")
        if len(out) == 0:
            out.append("-")
        while len(out) < 4:
            out.append(" ")
        return "".join(out)


class Direction(Enum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3


class Maze:
    def __init__(
        self,
        config: Config,
        grid: list[list[MazeCell]] | None = None,
        solution: list[Direction] | None = None,
    ):
        """Creates a maze with the config and optional grid and solution"""
        self.config = config
        self.grid = (
            [[MazeCell()] * config.width] * config.height
            if grid == None
            else grid
        )
        self.solution = [] if solution == None else solution

    def width(self) -> int:
        return self.config.width

    def height(self) -> int:
        return self.config.height

    def cell(self, x: int, y: int) -> MazeCell:
        """Returns a cell at a given position"""
        if x < 0 or x > self.config.width - 1:
            raise ValueError(
                "invalid x coord", "x", x, "width", self.config.width
            )
        if y < 0 or y > self.config.height - 1:
            raise ValueError(
                "invalid y coord", "y", y, "height", self.config.height
            )
        return self.grid[y][x]

    def test(self):
        self.grid[3][4].north = True
        self.solution.append(Direction.NORTH)
