from generator import (
    MazeGenerator,
    MazeGeneratorBfs,
    MazeGeneratorDfs,
    MazeGeneratorFuzzyBfs,
    MazeGeneratorOriginShift,
)
from maze import Maze
from validator import MazeValidator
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


def fuzz_many(
    clss: list[type[MazeGenerator]],
    size: Vector2,
    entry: Vector2,
    exit: Vector2,
    count: int,
) -> None:
    validator = MazeValidator()
    seed = 0
    for seed in range(count):
        for cls in clss:
            generator = cls(size, entry, exit, seed)
            grid = generator.generate()
            maze = Maze(grid, entry, exit)
            try:
                validator.all(maze, True)
                print(f"Validation passed: {cls.__name__}, seed = {seed}")
            except Exception as e:
                print(
                    f"Validation failure: {cls.__name__}, "
                    f"seed = {seed}, error = {e}"
                )
            finally:
                print(maze)


def main() -> None:
    print("Squigly")
    squigly = Maze.from_pixels_file("maps/squigly.txt")
    print(squigly)

    size = Vector2(20, 10)
    entry = Vector2(0, 0)
    exit = size - Vector2(1, 1)

    # print("entry", entry, "exit", exit)

    # generate_and_print(MazeGeneratorDfs, size, entry, exit)
    # generate_and_print(MazeGeneratorBfs, size, entry, exit)
    # generate_and_print(MazeGeneratorFuzzyBfs, size, entry, exit)
    # generate_and_print(
    #     MazeGeneratorOriginShift, Vector2(2, 2), Vector2(0, 0), Vector2(1, 1)
    # )
    # generate_and_print(
    #     MazeGeneratorOriginShift, Vector2(6, 6), Vector2(0, 0), Vector2(1, 1)
    # )
    # generate_and_print(MazeGeneratorOriginShift, size, entry, exit)

    fuzz_many(
        [MazeGeneratorDfs, MazeGeneratorOriginShift], size, entry, exit, 1
    )


if __name__ == "__main__":
    main()
