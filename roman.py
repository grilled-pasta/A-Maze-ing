from generator import (
    MazeGenerator,
    MazeGeneratorBfs,
    MazeGeneratorDfs,
    MazeGeneratorFuzzyBfs,
    MazeGeneratorOriginShift,
)
from maze import Maze
from grid_validator import GridValidator
from solver.solver import Solver
from solver.solver_dfs import SolverDfs
from vector2 import Vector2


def generate_solve_and_print(
    generator_cls: type[MazeGenerator],
    solver_cls: type[Solver],
    size: Vector2,
    entry: Vector2,
    exit: Vector2,
    seed: int = 0,
) -> None:
    generator = generator_cls(size, entry, exit, seed)
    grid = generator.generate()
    maze = Maze(grid, entry, exit)
    solver = solver_cls(maze)
    solver.solve()

    print(f"{generator_cls.__name__}\n{maze}")


def fuzz_many(
    clss: list[type[MazeGenerator]],
    size: Vector2,
    entry: Vector2,
    exit: Vector2,
    count: int,
) -> None:
    validator = GridValidator()
    seed = 0
    for seed in range(count):
        for cls in clss:
            generator = cls(size, entry, exit, seed)
            grid = generator.generate()
            try:
                validator.all(grid, True)
                print(f"Validation passed: {cls.__name__}, seed = {seed}")
            except Exception as e:
                print(
                    f"Validation failure: {cls.__name__}, "
                    f"seed = {seed}, error = {e}"
                )
            finally:
                print(grid)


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

    generate_solve_and_print(MazeGeneratorDfs, SolverDfs, size, entry, exit, 0)

    print("LOAD FROM DISK")
    maze = Maze.from_pixels_file("maps/map_01.txt")
    print(maze)


if __name__ == "__main__":
    main()
