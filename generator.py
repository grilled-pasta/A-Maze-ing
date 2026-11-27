from abc import ABC, abstractmethod

from typing_extensions import override

from config import Config
from maze import Maze, MazeCell


class MazeGenerator(ABC):
    @abstractmethod
    def generate_maze(self, config: Config) -> Maze:
        pass


class BadMazeGenerator(MazeGenerator):
    @override
    def generate_maze(self, config: Config) -> Maze:
        grid = [
            [MazeCell(True, True, True, True)] * config.width
        ] * config.height
        maze = Maze(config, grid=grid)

        # TODO: add 42 if it fits

        # TODO: generate a maze
        # break the path out

        # breakout strategy

        # TODO: solve it

        return maze
