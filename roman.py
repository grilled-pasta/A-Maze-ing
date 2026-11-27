from config import Config
from generator import BadMazeGenerator


def main():
    config = Config(
        width=30,
        height=20,
        entry=(2, 3),
        exit=(5, 6),
        output_file="todo",
        perfect=False,
    )
    generator = BadMazeGenerator()

    maze = generator.generate_maze(config)
    print("Created maze")
    for x in range(maze.width()):
        for y in range(maze.height()):
            cell = maze.cell(x, y)
            print(f"{cell}", end="")
        print()


if __name__ == "__main__":
    main()
