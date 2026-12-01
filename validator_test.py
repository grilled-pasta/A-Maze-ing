import unittest

from config import Config
from direction import Direction
from generator import MazeGeneratorBordered
from maze import Maze
from validator import MazeValidator, ValidationException
from vector2 import Vector2


class TestValidator(unittest.TestCase):
    def test_validator_external_borders(self) -> None:
        grid = MazeGeneratorBordered().generate_grid(
            Config(
                width=2,
                height=3,
                entry=(0, 0),
                exit=(1, 1),
                output_file="",
                perfect=False,
            )
        )
        maze = Maze(grid, Vector2(0, 0), Vector2(1, 1))
        MazeValidator.external_borders(maze)

    def test_validator_external_borders_error(self) -> None:
        grid = MazeGeneratorBordered().generate_grid(
            Config(
                width=2,
                height=3,
                entry=(0, 0),
                exit=(1, 1),
                output_file="",
                perfect=False,
            )
        )
        grid.set_cell_direction(Vector2(1, 0), Direction.NORTH, False)
        maze = Maze(grid, Vector2(0, 0), Vector2(1, 1))
        self.assertRaises(
            ValidationException, MazeValidator.external_borders, maze
        )


if __name__ == "__main__":
    unittest.main()
