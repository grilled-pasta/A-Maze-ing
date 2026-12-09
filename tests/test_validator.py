import unittest

from config import Config
from direction import Direction
from grid import Grid
from maze import Maze
from grid_validator import GridValidator, ValidationException
from vector2 import Vector2


class TestValidator(unittest.TestCase):
    # def test_invalid_entry_exit(self) -> None:
    #     cases = [
    #         {
    #             "name": "same",
    #             "entry": Vector2(0, 0),
    #             "exit": Vector2(0, 0),
    #             "size": Vector2(4, 4),
    #         }
    #     ]
    #     m = Maze()
    #     for c in cases:
    #         with self.subTest(c.name):
    #             pass

    def test_validator_detects_open_areas0(self) -> None:
        maze = Grid.from_pixels_file("tests/maps/3x3_area_0.txt")
        self.assertRaises(ValidationException, GridValidator.open_areas, maze)

    def test_validator_detects_open_areas1(self) -> None:
        maze = Grid.from_pixels_file("tests/maps/3x3_area_1.txt")
        self.assertRaises(ValidationException, GridValidator.open_areas, maze)

    def test_validator_detects_no_open_areas(self) -> None:
        maze = Grid.from_pixels_file("tests/maps/squigly.txt")
        GridValidator.open_areas(maze)

    # def test_validator_external_borders_error(self) -> None:
    #     grid = MazeGeneratorBordered().generate_grid(
    #         Config(
    #             width=2,
    #             height=3,
    #             entry=(0, 0),
    #             exit=(1, 1),
    #             output_file="",
    #             perfect=False,
    #         )
    #     )
    #     grid.set_cell_direction(Vector2(1, 0), Direction.NORTH, False)
    #     maze = Maze(grid, Vector2(0, 0), Vector2(1, 1))
    #     self.assertRaises(
    #         ValidationException, MazeValidator.external_borders, maze
    #     )


if __name__ == "__main__":
    unittest.main()
