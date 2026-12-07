from typing import Type

from generator import (
    MazeGenerator,
    MazeGeneratorBfs,
    MazeGeneratorDfs,
    MazeGeneratorFuzzyBfs,
    MazeGeneratorOriginShift,
)
from maze import Maze
from vector2 import Vector2


def generate_and_print(
    cls: type[MazeGenerator],
    size: Vector2,
    entry: Vector2,
    exit: Vector2,
    seed: int = 0,
) -> None:
    generator = cls(size, entry, exit, seed)
    grid = generator.generate()

    maze = Maze(grid, entry, exit)

    print(f"{cls.__name__}\n{maze}")


def main() -> None:
    print("Squigly")
    squigly = Maze.from_pixels_file("maps/squigly.txt")
    print(squigly)

    size = Vector2(20, 10)
    entry = Vector2(0, 0)
    exit = size - Vector2(1, 1)

    generate_and_print(MazeGeneratorDfs, size, entry, exit)
    generate_and_print(MazeGeneratorBfs, size, entry, exit)
    generate_and_print(MazeGeneratorFuzzyBfs, size, entry, exit)
    generate_and_print(
        MazeGeneratorOriginShift, Vector2(2, 2), Vector2(0, 0), Vector2(1, 1)
    )
    generate_and_print(
        MazeGeneratorOriginShift, Vector2(6, 6), Vector2(0, 0), Vector2(1, 1)
    )
    generate_and_print(MazeGeneratorOriginShift, size, entry, exit)


if __name__ == "__main__":
    main()
