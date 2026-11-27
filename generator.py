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
        maze = Maze.empty_from_size(
            width=config.width,
            height=config.height,
            entry=config.entry,
            exit=config.exit,
        )

        for _, _, cell in maze:
            cell.north = True
            cell.east = True
            cell.south = True
            cell.west = True

        # TODO: add 42 if it fits

        # TODO: generate a maze
        # break the path out

        # breakout strategy

        # TODO: solve it

        return maze


class OriginShiftMazeGenerator(MazeGenerator):
    @override
    def generate_maze(self, config: Config) -> Maze:
        maze = Maze.empty_from_size(
            width=config.width,
            height=config.height,
            entry=config.entry,
            exit=config.exit,
        )

        for x, _, cell in maze:
            cell.north = True
            cell.east = x == maze.width - 1
            cell.south = True
            cell.west = False

        # TODO: add 42 if it fits

        # TODO: generate a maze
        # break the path out

        # breakout strategy

        # TODO: solve it

        return maze
