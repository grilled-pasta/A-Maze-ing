import unittest

from generator import (
    MazeGenerator,
    # MazeGeneratorBfs,
    MazeGeneratorDfs,
    # MazeGeneratorFuzzyBfs,
    # MazeGeneratorOriginShift,
)
from grid_validator import GridValidator
from vector2 import Vector2


class TestFuzzGenerator(unittest.TestCase):
    def test_fuzz_generators(self) -> None:
        validator = GridValidator()
        clss: list[type[MazeGenerator]] = [
            MazeGeneratorDfs,
            # MazeGeneratorBfs,
            # MazeGeneratorOriginShift,
            # MazeGeneratorFuzzyBfs,
        ]

        size = Vector2(20, 10)
        entry = Vector2(0, 0)
        exit = size - Vector2(1, 1)
        count = 10

        for cls in clss:
            with self.subTest(f"fuzz {cls.__name__}"):
                for seed in range(count):
                    generator = cls(size, entry, exit, seed)
                    try:
                        grid = generator.generate()
                    except Exception as _:
                        print(f"Algo {cls.__name__}, seed {seed}")
                        print(f"Generation failed\n{generator._grid}")  # pyright: ignore[reportPrivateUsage]

                        raise
                    try:
                        validator.all(grid, True)
                    except Exception as _:
                        print(f"Grid\n{grid}")
                        raise
