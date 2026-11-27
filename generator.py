from abc import ABC, abstractmethod

from typing_extensions import override

from config import Config
from maze import Cell, Maze


class MazeGenerator(ABC):
    @abstractmethod
    def generate_maze(self, config: Config) -> Maze:
        pass


class BadMazeGenerator(MazeGenerator):
    @override
    def generate_maze(self, config: Config) -> Maze:
        grid = [
            [Cell(True, True, True, True) for _ in range(config.width)]
            for _ in range(config.height)
        ]

        maze = Maze(grid=grid, entry=config.entry, exit=config.exit)

        # TODO: add 42 if it fits

        # TODO: generate a maze
        # break the path out

        # breakout strategy

        # TODO: solve it

        return maze
