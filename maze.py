from io import StringIO
from typing import override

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
        wall = "x"
        empty = " "
        start = "S"
        end = "E"

        pixels = [
            [empty for _ in range(self.grid.get_width() * 3)]
            for _ in range(self.grid.get_height() * 3)
        ]

        for pos, cell in self.grid:
            if cell.north:
                pixels[pos.y * 3][pos.x * 3 + 0] = wall
                pixels[pos.y * 3][pos.x * 3 + 1] = wall
                pixels[pos.y * 3][pos.x * 3 + 2] = wall
            if cell.south:
                pixels[pos.y * 3 + 2][pos.x * 3 + 0] = wall
                pixels[pos.y * 3 + 2][pos.x * 3 + 1] = wall
                pixels[pos.y * 3 + 2][pos.x * 3 + 2] = wall
            if cell.west:
                pixels[pos.y * 3 + 0][pos.x * 3 + 0] = wall
                pixels[pos.y * 3 + 1][pos.x * 3 + 0] = wall
                pixels[pos.y * 3 + 2][pos.x * 3 + 0] = wall
            if cell.east:
                pixels[pos.y * 3 + 0][pos.x * 3 + 2] = wall
                pixels[pos.y * 3 + 1][pos.x * 3 + 2] = wall
                pixels[pos.y * 3 + 2][pos.x * 3 + 2] = wall

        pixels[self.entry.y * 3 + 1][self.entry.x * 3 + 1] = start
        pixels[self.exit.y * 3 + 1][self.exit.x * 3 + 1] = end
        buffer = StringIO()

        for row in pixels:
            for pixel in row:
                buffer.write(pixel)
            buffer.write("\n")

        return buffer.getvalue()
