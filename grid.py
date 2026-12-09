from collections.abc import Iterator
from io import StringIO
from typing import Self, override
from warnings import deprecated

from cell import Cell
from constants import PixelChars
from direction import Direction
from vector2 import Vector2

GridIterable = tuple[Vector2, Cell]


class Grid:
    def __init__(self, items: list[list[Cell]]) -> None:
        self._items = items
        self._width = len(items[0]) if items else 0
        self._height = len(items)

    @classmethod
    def from_size(
        cls, width: int, height: int, initial_value: Cell | None = None
    ) -> Self:
        value = Cell() if initial_value == None else initial_value

        return cls(
            [[value.copy() for _ in range(width)] for _ in range(height)]
        )

    @classmethod
    def from_pixels_str(cls, pixels_str: str) -> Self:
        lines = pixels_str.splitlines()
        height = (len(lines) - 1) // 2
        width = (len(lines[0]) - 1) // 2
        grid = cls.from_size(width, height)

        wall_char = PixelChars.WALL.value
        for y in range(height):
            for x in range(width):
                pos = Vector2(x, y)
                # top row
                if lines[y * 2][x * 2 + 1] == wall_char:
                    grid.get_cell(pos).set_direction(Direction.NORTH, True)
                # middle row
                if lines[y * 2 + 1][x * 2] == wall_char:
                    grid.get_cell(pos).set_direction(Direction.WEST, True)
                if lines[y * 2 + 1][x * 2 + 2] == wall_char:
                    grid.get_cell(pos).set_direction(Direction.EAST, True)
                # bottom row
                if lines[y * 2 + 2][x * 2 + 1] == wall_char:
                    grid.get_cell(pos).set_direction(Direction.SOUTH, True)

        return grid

    def get_width(self) -> int:
        return self._width

    def get_height(self) -> int:
        return self._height

    def get_size_vector(self) -> Vector2:
        return Vector2(self._width, self._height)

    def __iter__(self) -> Iterator[GridIterable]:
        """iterates over the items from left-to-right, top-to-bottom"""
        for y in range(self._height):
            for x in range(self._width):
                yield Vector2(x, y), self._items[y][x]

    def row(self, y: int) -> Iterator[GridIterable]:
        """iterates a single row left-to-right at a given y coordinate"""
        real_y = range(self._height)[y]
        for x in range(self._width):
            yield Vector2(x, real_y), self.get_cell(Vector2(x, real_y))

    def column(self, x: int) -> Iterator[GridIterable]:
        """iterates a single column top-to-bottom at a given x coordinate.
        Negative columns work like in normal list access"""
        real_x = range(self._width)[x]
        for y in range(self._height):
            yield Vector2(real_x, y), self.get_cell(Vector2(real_x, y))

    @deprecated("Depricated. Use get_neighbor instead")
    def neighbor(self, position: Vector2, direction: Vector2) -> Cell | None:
        """Returns reference to an item at a given position in a given
        direction. Returns None when out of bounds"""
        dest = position + direction
        if Vector2.zero() <= dest < self.get_size_vector():
            return self.get_cell(dest)
        return None

    def get_neighbor(
        self, position: Vector2, direction: Direction
    ) -> Cell | None:
        """Returns reference to an item at a given position in a given
        direction. Returns None when out of bounds"""
        dest = position + direction.value
        if Vector2.zero() <= dest < self.get_size_vector():
            return self.get_cell(dest)
        return None

    def get_neighbor_must(
        self, position: Vector2, direction: Direction
    ) -> Cell:
        """Returns reference to an item at a given position in a given
        direction. Raises exception when out of bounds"""
        dest = position + direction.value
        if Vector2.zero() <= dest < self.get_size_vector():
            return self.get_cell(dest)
        raise Exception("neighbor out of bounds")

    def get_cell(self, coord: Vector2) -> Cell:
        """Get value at a given coordinate.
        TODO: check the bounds and show friendly error message"""
        return self._items[coord.y][coord.x]

    def set_cell(self, coord: Vector2, value: Cell) -> None:
        """Sets value at a given coordinate.
        TODO: check the bounds and show friendly error message"""
        self._items[coord.y][coord.x] = value

    def set_cell_direction(
        self, coord: Vector2, dir: Direction, value: bool
    ) -> None:
        """Sets a direction at the given coordinate."""
        self.get_cell(coord).set_direction(dir, value)

    def to_pixels(self) -> list[list[PixelChars]]:
        """Pixels used for debug rendering"""
        pixels = [
            [PixelChars.EMPTY for _ in range(self.get_width() * 2 + 1)]
            for _ in range(self.get_height() * 2 + 1)
        ]

        for pos, cell in self:
            if cell.is_solid():
                pixels[pos.y * 2 + 1][pos.x * 2 + 1] = PixelChars.SOLID
            if cell.north:
                pixels[pos.y * 2][pos.x * 2 + 0] = PixelChars.WALL
                pixels[pos.y * 2][pos.x * 2 + 1] = PixelChars.WALL
                pixels[pos.y * 2][pos.x * 2 + 2] = PixelChars.WALL
            if cell.south:
                pixels[pos.y * 2 + 2][pos.x * 2 + 0] = PixelChars.WALL
                pixels[pos.y * 2 + 2][pos.x * 2 + 1] = PixelChars.WALL
                pixels[pos.y * 2 + 2][pos.x * 2 + 2] = PixelChars.WALL
            if cell.west:
                pixels[pos.y * 2 + 0][pos.x * 2 + 0] = PixelChars.WALL
                pixels[pos.y * 2 + 1][pos.x * 2 + 0] = PixelChars.WALL
                pixels[pos.y * 2 + 2][pos.x * 2 + 0] = PixelChars.WALL
            if cell.east:
                pixels[pos.y * 2 + 0][pos.x * 2 + 2] = PixelChars.WALL
                pixels[pos.y * 2 + 1][pos.x * 2 + 2] = PixelChars.WALL
                pixels[pos.y * 2 + 2][pos.x * 2 + 2] = PixelChars.WALL

        return pixels

    @override
    def __eq__(self, other: object) -> bool:
        return str(self) == str(other)

    @override
    def __str__(self) -> str:
        pixels = self.to_pixels()
        buffer = StringIO()

        for row in pixels:
            for pixel in row:
                _ = buffer.write(pixel.value)
            _ = buffer.write("\n")

        return buffer.getvalue()

    @override
    def __repr__(self) -> str:
        return self.__str__()
