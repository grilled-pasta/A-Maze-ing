import unittest

from cell import Cell
from config import Config
from direction import Direction
from generator import BorderedMazeGenerator
from grid import Grid
from vector2 import Vector2


def test_grid() -> Grid:
    return Grid(
        [
            [
                Cell(north=True, west=True),
                Cell(north=True, east=True),
            ],
            [
                Cell(south=True, west=True),
                Cell(south=True, east=True),
            ],
        ]
    )


class TestGridToString(unittest.TestCase):
    def test_grid_get_cell(self) -> None:
        grid = test_grid()
        self.assertEqual(
            Cell(north=True, west=True), grid.get_cell(Vector2(0, 0))
        )
        self.assertEqual(
            Cell(south=True, east=True), grid.get_cell(Vector2(1, 1))
        )

    def test_grid_get_neighbor(self) -> None:
        grid = test_grid()
        self.assertEqual(
            Cell(north=True, west=True),
            grid.neighbor(Vector2(1, 0), Direction.WEST.as_vector()),
        )
        self.assertEqual(
            None, grid.neighbor(Vector2(0, 0), Direction.WEST.as_vector())
        )

        self.assertEqual(
            Cell(south=True, east=True),
            grid.neighbor(Vector2(1, 0), Direction.SOUTH.as_vector()),
        )
        self.assertEqual(
            None, grid.neighbor(Vector2(1, 1), Direction.SOUTH.as_vector())
        )

    def test_grid_to_string_square(self) -> None:
        grid = test_grid()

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


if __name__ == "__main__":
    unittest.main()
