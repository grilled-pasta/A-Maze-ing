import unittest

from config import Config
from generator import MazeGeneratorBordered
from maze import Maze
from vector2 import Vector2


class TestMazeToString(unittest.TestCase):
    def test_maze_serialization_round_trip(self) -> None:
        grid = MazeGeneratorBordered().generate_grid(
            Config.minimal(2, 3, False)
        )
        maze = Maze(grid, Vector2(0, 0), Vector2(1, 2))
        maze_str = str(maze)
        reloaded = Maze.from_pixels_str(maze_str)

        self.assertEqual(maze, reloaded)


if __name__ == "__main__":
    unittest.main()
