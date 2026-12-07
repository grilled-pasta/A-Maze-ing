from cell import Cell
from config import Config
from generator import MazeGeneratorDfs, MazeGeneratorBfs
from grid import Grid
from maze import Maze
from vector2 import Vector2


def main() -> None:
    # print("Square")
    # square = Maze(
    #     grid=Grid(
    #         [
    #             [
    #                 Cell(north=True, west=True),
    #                 Cell(north=True, east=True),
    #             ],
    #             [
    #                 Cell(south=True, west=True),
    #                 Cell(south=True, east=True),
    #             ],
    #         ]
    #     ),
    #     entry=Vector2(0, 0),
    #     exit=Vector2(1, 1),
    # )
    # print(square)
    #
    # bordered_grid = MazeGeneratorBordered().generate_grid(
    #     Config(
    #         width=5,
    #         height=3,
    #         entry=(2, 3),
    #         exit=(5, 6),
    #         output_file="todo",
    #         perfect=False,
    #     )
    # )
    # print("Rectangle")
    # print(bordered_grid)
    #
    # print("Squigly")
    # squigly = Maze.from_pixels_file("maps/squigly.txt")
    # print(squigly)
    #
    print("DFS")
    dfs = MazeGeneratorDfs().generate_grid(Config.minimal(6, 4))
    print(dfs)
    dfs = MazeGeneratorDfs().generate_grid(Config.minimal(30, 10))
    print(dfs)

    print("BFS")
    dfs = MazeGeneratorBfs().generate_grid(Config.minimal(6, 4))
    print(dfs)
    dfs = MazeGeneratorBfs().generate_grid(Config.minimal(30, 10))
    print(dfs)


if __name__ == "__main__":
    main()
