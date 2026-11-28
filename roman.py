from config import Config
from debug import debug_pretty_print_maze, debug_print_maze
from generator import BadMazeGenerator, OriginShiftMazeGenerator
from maze import Cell, Maze


def main():
    print("Simple")
    simple = Maze(
        grid=[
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
        ],
        entry=(0, 1),
        exit=(2, 3),
    )
    debug_print_maze(simple)
    debug_pretty_print_maze(simple)

    config = Config(
        width=6,
        height=10,
        entry=(2, 3),
        exit=(5, 6),
        output_file="todo",
        perfect=False,
    )
    generator = OriginShiftMazeGenerator(10)

    print("Origin Shift generator")
    maze = generator.generate_maze(config)

    debug_print_maze(maze)
    debug_pretty_print_maze(maze)


if __name__ == "__main__":
    main()
