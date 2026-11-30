import unittest

from config import Config
from generator import BorderedMazeGenerator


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


if __name__ == "__main__":
    unittest.main()
