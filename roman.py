from generator import MazeGeneratorBfs, MazeGeneratorDfs, MazeGeneratorFuzzyBfs
from maze import Maze
from vector2 import Vector2


def main() -> None:
    print("Squigly")
    squigly = Maze.from_pixels_file("maps/squigly.txt")
    print(squigly)

    print("DFS")
    grid = MazeGeneratorDfs(
        Vector2(6, 4), Vector2(0, 0), Vector2(0, 0)
    ).generate()
    print(grid)
    # grid = MazeGeneratorDfs.minimal(Vector2(30, 10)).generate()
    # print(grid)
    #
    print("BFS")
    grid = MazeGeneratorBfs.minimal(Vector2(6, 4)).generate()
    print(grid)
    # grid = MazeGeneratorBfs.minimal(Vector2(30, 10)).generate()
    # print(grid)
    print("Fuzzy BFS")
    grid = MazeGeneratorFuzzyBfs.minimal(Vector2(30, 10), 5).generate()
    print(grid)


if __name__ == "__main__":
    main()
