import unittest

from generator import MazeGeneratorDfs
from maze import Maze
from vector2 import Vector2


class TestMazeToString(unittest.TestCase):
    def test_maze_string_roundtrip(self) -> None:
        maze = Maze.from_pixels_file("tests/maps/squigly.txt")
        loaded = Maze.from_pixels_str(str(maze))

        self.assertEqual(maze, loaded)

    def test_maze_serialization_round_trip(self) -> None:
        grid = MazeGeneratorDfs(
            Vector2(3, 3),
            Vector2(0, 0),
            Vector2(1, 2),
        ).generate()
        maze = Maze(grid, Vector2(0, 0), Vector2(1, 2))
        maze_str = str(maze)
        reloaded = Maze.from_pixels_str(maze_str)

        self.assertEqual(maze, reloaded)


if __name__ == "__main__":
    unittest.main()
