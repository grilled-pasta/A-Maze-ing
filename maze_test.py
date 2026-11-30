import unittest

from config import Config
from generator import BorderedMazeGenerator
from grid import Grid
from maze import Maze
from vector2 import Vector2


class TestMazeToString(unittest.TestCase):
    def test_maze_to_string_square(self) -> None:
        grid = BorderedMazeGenerator().generate_grid(
            Config(
                width=2,
                height=2,
                entry=(0, 0),
                exit=(1, 1),
                output_file="",
                perfect=False,
            )
        )

        self.assertEqual(str(grid), "xxxxx\nx   x\nx   x\nx   x\nxxxxx\n")

    def test_grid_serialization_round_trip(self) -> None:
        grid = BorderedMazeGenerator().generate_grid(
            Config(
                width=2,
                height=3,
                entry=(0, 0),
                exit=(1, 1),
                output_file="",
                perfect=False,
            )
        )
        grid_str = str(grid)
        reloaded = Grid.from_pixels_str(grid_str)

        self.assertEqual(grid, reloaded)

    def test_maze_serialization_round_trip(self) -> None:
        grid = BorderedMazeGenerator().generate_grid(
            Config(
                width=2,
                height=3,
                entry=(0, 0),
                exit=(1, 1),
                output_file="",
                perfect=False,
            )
        )
        maze = Maze(grid, Vector2(0, 0), Vector2(1, 2))
        maze_str = str(maze)
        reloaded = Maze.from_pixels_str(maze_str)

        self.assertEqual(maze, reloaded)


if __name__ == "__main__":
    unittest.main()
