import unittest

from cell import Cell
from config import Config
from direction import Direction
from generator import MazeGeneratorBordered
from grid import Grid
from vector2 import Vector2

top_left = Cell(north=True, west=True)
top_right = Cell(north=True, east=True)
bottom_left = Cell(south=True, west=True)
bottom_right = Cell(south=True, east=True)


def test_grid() -> Grid:
    return Grid(
        [
            [
                top_left,
                top_right,
            ],
            [
                bottom_left,
                bottom_right,
            ],
        ]
    )


class TestGridToString(unittest.TestCase):
    def test_grid_get_cell(self) -> None:
        grid = test_grid()
        self.assertEqual(top_left, grid.get_cell(Vector2(0, 0)))
        self.assertEqual(bottom_right, grid.get_cell(Vector2(1, 1)))

    def test_grid_get_neighbor(self) -> None:
        grid = test_grid()
        self.assertEqual(
            top_left,
            grid.neighbor(Vector2(1, 0), Direction.WEST.as_vector()),
        )
        self.assertEqual(
            None, grid.neighbor(Vector2(0, 0), Direction.WEST.as_vector())
        )

        self.assertEqual(
            bottom_right,
            grid.neighbor(Vector2(1, 0), Direction.SOUTH.as_vector()),
        )
        self.assertEqual(
            None, grid.neighbor(Vector2(1, 1), Direction.SOUTH.as_vector())
        )

    def test_iterator(self) -> None:
        grid = test_grid()

        self.assertEqual(
            list(grid),
            [
                (Vector2(0, 0), top_left),
                (Vector2(1, 0), top_right),
                (Vector2(0, 1), bottom_left),
                (Vector2(1, 1), bottom_right),
            ],
        )

    def test_row_iterator(self) -> None:
        grid = test_grid()

        self.assertEqual(
            list(grid.row(0)),
            [
                (Vector2(0, 0), top_left),
                (Vector2(1, 0), top_right),
            ],
        )

    def test_row_iterator_negative(self) -> None:
        grid = test_grid()

        self.assertEqual(
            list(grid.row(-1)),
            [
                (Vector2(0, 1), bottom_left),
                (Vector2(1, 1), bottom_right),
            ],
        )

    def test_column_iterator(self) -> None:
        grid = test_grid()

        self.assertEqual(
            list(grid.column(0)),
            [
                (Vector2(0, 0), top_left),
                (Vector2(0, 1), bottom_left),
            ],
        )

    def test_column_iterator_negative(self) -> None:
        grid = test_grid()

        self.assertEqual(
            list(grid.column(-1)),
            [
                (Vector2(1, 0), top_right),
                (Vector2(1, 1), bottom_right),
            ],
        )

    def test_grid_to_string_square(self) -> None:
        grid = test_grid()

        self.assertEqual(str(grid), "xxxxx\nx   x\nx   x\nx   x\nxxxxx\n")

    def test_grid_serialization_round_trip(self) -> None:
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
        grid_str = str(grid)
        reloaded = Grid.from_pixels_str(grid_str)

        self.assertEqual(grid, reloaded)


if __name__ == "__main__":
    unittest.main()
