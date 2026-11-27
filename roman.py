from config import Config
from generator import MazeGenerator
from maze import Maze


def main():
    config = Config(
        width=30,
        height=20,
        entry=(2, 3),
        exit=(5, 6),
        output_file="todo",
        perfect=False,
    )
    maze = Maze(config)

    print("Created maze")
    print("height", maze.height(), "width", maze.width())

    gen = MazeGenerator(config)

    maze = gen.generate_maze()
    print("Created maze")
    print("height", maze.height(), "width", maze.width())


if __name__ == "__main__":
    main()
