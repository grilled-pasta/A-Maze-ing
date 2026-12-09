import unittest

from config import Config
from direction import Direction
from grid import Grid
from maze import Maze
from grid_validator import GridValidator, ValidationException
from vector2 import Vector2


class TestValidator(unittest.TestCase):
    def test_validator_valid_all(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/squigly.txt")
        GridValidator.all(grid, True)

    def test_validator_valid_borders(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/3x3_area_0.txt")
        GridValidator.external_borders(grid)

    def test_validator_invalid_borders(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/invalid_borders.txt")
        self.assertRaises(
            ValidationException, GridValidator.external_borders, grid
        )

    def test_validator_valid_coherency(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/squigly.txt")
        GridValidator.coherency(grid)

    def test_validator_invalid_coherency(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/squigly.txt")

        grid.get_cell(Vector2(0, 0)).set_wall(Direction.EAST, False)
        self.assertRaises(ValidationException, GridValidator.coherency, grid)

    def test_validator_valid_connectivity(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/squigly.txt")
        GridValidator.connectivity(grid)

    def test_validator_invalid_connectivity(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/invalid_connectivity.txt")
        self.assertRaises(
            ValidationException, GridValidator.connectivity, grid
        )

    def test_validator_valid_open_areas(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/squigly.txt")
        GridValidator.open_areas(grid)

    def test_validator_invalid_open_areas0(self) -> None:
        for map in ["tests/maps/3x3_area_0.txt", "tests/maps/3x3_area_1.txt"]:
            grid = Grid.from_pixels_file(map)
            self.assertRaises(
                ValidationException, GridValidator.open_areas, grid
            )

    def test_validator_valid_perfect_one_path(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/squigly.txt")
        GridValidator.perfect_one_path(grid)

    def test_validator_invalid_perfect_one_path(self) -> None:
        grid = Grid.from_pixels_file("tests/maps/invalid_perfect_one_path.txt")
        self.assertRaises(
            ValidationException, GridValidator.perfect_one_path, grid
        )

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
