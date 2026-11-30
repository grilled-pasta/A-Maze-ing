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
        wall = "█"
        empty = " "
        start = "S"
        end = "E"

        pixels = [
            [empty for _ in range(self.grid.get_width() * 2 + 1)]
            for _ in range(self.grid.get_height() * 2 + 1)
        ]

        for pos, cell in self.grid:
            if cell.north:
                pixels[pos.y * 2][pos.x * 2 + 0] = wall
                pixels[pos.y * 2][pos.x * 2 + 1] = wall
                pixels[pos.y * 2][pos.x * 2 + 2] = wall
            if cell.south:
                pixels[pos.y * 2 + 2][pos.x * 2 + 0] = wall
                pixels[pos.y * 2 + 2][pos.x * 2 + 1] = wall
                pixels[pos.y * 2 + 2][pos.x * 2 + 2] = wall
            if cell.west:
                pixels[pos.y * 2 + 0][pos.x * 2 + 0] = wall
                pixels[pos.y * 2 + 1][pos.x * 2 + 0] = wall
                pixels[pos.y * 2 + 2][pos.x * 2 + 0] = wall
            if cell.east:
                pixels[pos.y * 2 + 0][pos.x * 2 + 2] = wall
                pixels[pos.y * 2 + 1][pos.x * 2 + 2] = wall
                pixels[pos.y * 2 + 2][pos.x * 2 + 2] = wall

        pixels[self.entry.y * 2 + 1][self.entry.x * 2 + 1] = start
        pixels[self.exit.y * 2 + 1][self.exit.x * 2 + 1] = end
        buffer = StringIO()

        for row in pixels:
            for pixel in row:
                buffer.write(pixel)
            buffer.write("\n")

        return buffer.getvalue()
