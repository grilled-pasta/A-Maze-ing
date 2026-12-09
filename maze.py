from io import StringIO
from math import remainder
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

    @classmethod
    def from_pixels_str(cls, pixels_str: str) -> Maze:
        grid = Grid.from_pixels_str(pixels_str)

        # allow empty lines
        lines = [line for line in pixels_str.splitlines() if line != ""]
        height = (len(lines) - 1) // 2
        width = (len(lines[0]) - 1) // 2

        entry_v: Vector2 | None = None
        exit_v: Vector2 | None = None
        entry_char = PixelChars.ENTRY.value
        exit_char = PixelChars.EXIT.value
        solution_char = PixelChars.SOLUTION.value
        for y in range(height):
            for x in range(width):
                pos = Vector2(x, y)
                # middle row
                if lines[y * 2 + 1][x * 2 + 1] == entry_char:
                    entry_v = pos
                elif lines[y * 2 + 1][x * 2 + 1] == exit_char:
                    exit_v = pos

        if entry_v == None:
            raise Exception("Entry not found!")

        if exit_v == None:
            raise Exception("Exit not found!")

        # load the solution
        solution: list[Direction] = []

        pos = entry_v.copy()
        prev: Direction | None = None
        while pos != exit_v:
            remaning = 4
            for dir in Direction:
                remaning -= 1
                # do not iterate backwards
                if prev != None and dir == -prev:
                    continue
                if (
                    lines[pos.y * 2 + 1 + dir.value.y][
                        pos.x * 2 + 1 + dir.value.x
                    ]
                    == solution_char
                ):
                    pos += dir.value
                    prev = dir
                    solution.append(dir)
                    # ugly as ass code :)
                    remaning += 42
                    break
            if remaning == 0:
                break

        return cls(grid, entry_v, exit_v, solution)

    @classmethod
    def from_pixels_file(cls, filename: str) -> "Maze":
        with open(filename, "r") as file:
            pixels_str = file.read()
            return cls.from_pixels_str(pixels_str)

    @override
    def __str__(self) -> str:
        pixels = self.grid.to_pixels()

        # draw the solution
        pos = self.entry.copy()
        for dir in self.solution:
            pixels[pos.y * 2 + 1][pos.x * 2 + 1] = PixelChars.SOLUTION
            pixels[pos.y * 2 + 1 + dir.value.y][
                pos.x * 2 + 1 + dir.value.x
            ] = PixelChars.SOLUTION
            pos += dir.value
            pixels[pos.y * 2 + 1][pos.x * 2 + 1] = PixelChars.SOLUTION

        pixels[self.entry.y * 2 + 1][self.entry.x * 2 + 1] = PixelChars.ENTRY
        pixels[self.exit.y * 2 + 1][self.exit.x * 2 + 1] = PixelChars.EXIT

        buffer = StringIO()

        for row in pixels:
            for pixel in row:
                buffer.write(pixel.value)
            buffer.write("\n")

        return buffer.getvalue()

    @override
    def __eq__(self, other: object) -> bool:
        return str(self) == str(other)
