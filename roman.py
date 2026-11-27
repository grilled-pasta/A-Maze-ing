from config import Config
from generator import BadMazeGenerator, OriginShiftMazeGenerator
from maze import Cell, Maze


def main():
    print("Empty maze")
    empty = Maze(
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
    for x, y, cell in empty:
        print(cell, end="")
        if x == empty.width - 1:
            print()

    config = Config(
        width=30,
        height=20,
        entry=(2, 3),
        exit=(5, 6),
        output_file="todo",
        perfect=False,
    )
    generator = OriginShiftMazeGenerator()

    print("Origin Shift generator")
    maze = generator.generate_maze(config)
    for x, y, cell in maze:
        print(cell, end="")
        if x == maze.width - 1:
            print()


if __name__ == "__main__":
    main()
