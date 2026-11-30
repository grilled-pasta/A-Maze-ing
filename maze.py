from io import StringIO
from typing import override

from constants import PixelChars
from direction import Direction
from grid import Grid
from vector2 import Vector2


class Maze:
    def __init__(
        self,
        grid: Grid,
        entry: Vector2,
        exit: Vector2,
        solution: list[Direction] | None = None,
    ) -> None:
        self.grid = grid
        self.entry = entry
        self.exit = exit
        self.solution = [] if solution == None else solution

    def test(self) -> None:
        self.grid.get(Vector2(3, 4)).north = True
        self.solution.append(Direction.NORTH)

    @override
    def __str__(self) -> str:
        pixels = [
            [PixelChars.EMPTY for _ in range(self.grid.get_width() * 2 + 1)]
            for _ in range(self.grid.get_height() * 2 + 1)
        ]

        for pos, cell in self.grid:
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

        pixels[self.entry.y * 2 + 1][self.entry.x * 2 + 1] = PixelChars.ENTRY
        pixels[self.exit.y * 2 + 1][self.exit.x * 2 + 1] = PixelChars.EXIT
        buffer = StringIO()

        for row in pixels:
            for pixel in row:
                buffer.write(pixel.value)
            buffer.write("\n")

        return buffer.getvalue()
