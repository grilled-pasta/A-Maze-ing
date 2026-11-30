import random
from collections.abc import Iterator
from enum import Enum
from io import StringIO

from typing_extensions import override

from config import Coordinate
from constants import MAZE_CHARACTER_EMPTY, MAZE_CHARACTER_WALL


class Direction(Enum):
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8

    def vector_tuple(self) -> tuple[int, int]:
        """
        returns (y, x) vector of the current direction
        (row, column) vector!!!
        x goes left to right
        y goes top to bottom
        """
        if self == Direction.NORTH:
            return (-1, 0)
        elif self == Direction.EAST:
            return (0, 1)
        elif self == Direction.SOUTH:
            return (1, 0)
        return (0, -1)

    @classmethod
    def random(cls) -> "Direction":
        r = random.randint(0, 3)
        if r == 0:
            return Direction.NORTH
        elif r == 1:
            return Direction.EAST
        elif r == 2:
            return Direction.SOUTH
        return Direction.WEST


class Cell:
    """Represent a single cell with 4 possible wall directions.
    When all 4 walls are true, this cell is considered a 42 letter"""

    def __init__(
        self,
        north: bool = False,
        east: bool = False,
        south: bool = False,
        west: bool = False,
    ) -> None:
        self.north = north
        self.east = east
        self.south = south
        self.west = west

    def set_direction(self, dir: Direction, value: bool) -> None:
        match dir:
            case Direction.NORTH:
                self.north = value
            case Direction.EAST:
                self.east = value
            case Direction.SOUTH:
                self.south = value
            case Direction.WEST:
                self.west = value

    def set_to_42_letter(self) -> None:
        self.north = True
        self.east = True
        self.south = True
        self.west = True

    def is_42_letter(self) -> bool:
        return self.north and self.east and self.south and self.west

    @override
    def __str__(self) -> str:
        if self.is_42_letter():
            return "LLLL"
        out: list[str] = ["-", "-", "-", "-"]
        if self.north:
            out[0] = "N"
        if self.east:
            out[1] = "E"
        if self.south:
            out[2] = "S"
        if self.west:
            out[3] = "W"
        return "".join(out)


CellIterable = tuple[int, int, Cell]


class Maze:
    def __init__(
        self,
        grid: list[list[Cell]],
        entry: Coordinate,
        exit: Coordinate,
        solution: list[Direction] | None = None,
    ) -> None:
        """Creates a maze with the config and optional grid and solution"""
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0]) if len(grid) > 0 else 0
        self.entry = entry
        self.exit = exit
        self.solution = [] if solution == None else solution

    @classmethod
    def empty_from_size(
        cls,
        width: int,
        height: int,
        entry: Coordinate,
        exit: Coordinate,
        solution: list[Direction] | None = None,
    ) -> "Maze":
        return cls(
            grid=[[Cell() for _ in range(width)] for _ in range(height)],
            entry=entry,
            exit=exit,
            solution=solution,
        )

    def __iter__(self) -> Iterator[CellIterable]:
        """iterates over the cells from left-to-right, then top-to-bottom"""
        for y in range(self.height):
            for x in range(self.width):
                yield x, y, self.grid[y][x]

    def row(self, y: int) -> Iterator[CellIterable]:
        """iterates a single row left-to-right at a given y coordinate"""
        real_y = y if y > 0 else self.height - y
        for x in range(self.width):
            yield x, real_y, self.grid[y][x]

    def column(self, x: int) -> Iterator[CellIterable]:
        """iterates a single column top-to-bottom at a given x coordinate.
        Negative columns work like in normal list access"""
        real_x = x if x > 0 else self.width - x
        for y in range(self.height):
            yield real_x, y, self.grid[y][x]

    def cell(self, x: int, y: int) -> Cell:
        """Returns reference to a cell at a given position"""
        return self.grid[y][x]

    def neighbor(self, x: int, y: int, direction: Direction) -> Cell | None:
        """Returns reference to a cell at a given position in a given
        direction. Returns None when out of bounds"""
        dir_tup = direction.vector_tuple()
        dest_x = x + dir_tup[1]
        dest_y = y + dir_tup[0]
        if dest_x < 0 or dest_y < 0:
            return None
        if dest_x > self.width:
            return None
        if dest_y > self.height:
            return None
        return self.grid[dest_y][dest_x]

    def to_pixels(self) -> list[list[bool]]:
        """Pixels used for debug rendering"""
        pixels = [
            [False for _ in range(self.width * 3)]
            for _ in range(self.height * 3)
        ]

        for x, y, cell in self:
            if cell.north:
                pixels[y * 3][x * 3 + 0] = True
                pixels[y * 3][x * 3 + 1] = True
                pixels[y * 3][x * 3 + 2] = True
            if cell.south:
                pixels[y * 3 + 2][x * 3 + 0] = True
                pixels[y * 3 + 2][x * 3 + 1] = True
                pixels[y * 3 + 2][x * 3 + 2] = True
            if cell.west:
                pixels[y * 3 + 0][x * 3 + 0] = True
                pixels[y * 3 + 1][x * 3 + 0] = True
                pixels[y * 3 + 2][x * 3 + 0] = True
            if cell.east:
                pixels[y * 3 + 0][x * 3 + 2] = True
                pixels[y * 3 + 1][x * 3 + 2] = True
                pixels[y * 3 + 2][x * 3 + 2] = True
        return pixels

    @override
    def __str__(self) -> str:
        pixels = self.to_pixels()
        buffer = StringIO()

        for row in pixels:
            for pixel in row:
                buffer.write(
                    MAZE_CHARACTER_WALL if pixel else MAZE_CHARACTER_EMPTY
                )
            buffer.write("\n")

        return buffer.getvalue()

    def test(self) -> None:
        self.grid[3][4].north = True
        self.solution.append(Direction.NORTH)
