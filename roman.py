from cell import Cell
from config import Config
from generator import BorderedMazeGenerator
from grid import Grid
from maze import Maze
from vector2 import Vector2


def main() -> None:
    print("Square")
    square = Maze(
        grid=Grid(
            [
                [
                    Cell(north=True, west=True),
                    Cell(north=True),
                    Cell(north=True),
                    Cell(north=True, east=True),
                ],
                [
                    Cell(west=True),
                    Cell(),
                    Cell(),
                    Cell(east=True),
                ],
                [
                    Cell(west=True),
                    Cell(),
                    Cell(),
                    Cell(east=True),
                ],
                [
                    Cell(south=True, west=True),
                    Cell(south=True),
                    Cell(south=True),
                    Cell(south=True, east=True),
                ],
            ]
        ),
        entry=Vector2(1, 0),
        exit=Vector2(3, 3),
    )
    print(square)

    bordered_grid = BorderedMazeGenerator().generate_grid(
        Config(
            width=5,
            height=3,
            entry=(2, 3),
            exit=(5, 6),
            output_file="todo",
            perfect=False,
        )
    )
    print("Rectangle")
    print(bordered_grid)

    print("Squigly")
    squigly = Maze.from_pixels_file("maps/squigly.txt")
    print(squigly)


if __name__ == "__main__":
    main()
