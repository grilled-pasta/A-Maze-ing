from abc import ABC, abstractmethod

from typing_extensions import override

from config import Config
from maze import Cell, Direction, Maze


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

        dirs = [[Direction.EAST] * (config.width + 1)] * (config.height + 1)

        for y in range(config.height + 1):
            dirs[y][config.width] = Direction.SOUTH

        # origin = (maze.width - 1, maze.height - 1)
        # direction = Direction.WEST
        # for _ in range(config.width * config.height * 10):
        #     # Move origin to the needed direction, modifying the walls
        #
        #
        #     # Pick a random direction (possible)

        # convert them back

        maze = Maze.empty_from_size(
            width=config.width,
            height=config.height,
            entry=config.entry,
            exit=config.exit,
        )

        def safe_set_true(x: int, y: int, dir: Direction):
            if x < 0 or x > config.width - 1:
                return
            if y < 0 or y > config.height - 1:
                return
            maze.cell(x, y).set_direction(dir, True)

        def set_values(x: int, y: int, dir: Direction):
            # 1,1N -> 0,0E & 1,0W
            # 1,1S -> 0,1E & 1,1W
            # 1,1E -> 0,1S & 1,1N
            # 1,1W -> 0,0S & 0,1N
            if dir == Direction.NORTH:
                safe_set_true(x - 1, y - 1, Direction.EAST)
                safe_set_true(x, y - 1, Direction.WEST)
            elif dir == Direction.SOUTH:
                safe_set_true(x - 1, y, Direction.EAST)
                safe_set_true(x, y, Direction.WEST)
            elif dir == Direction.EAST:
                safe_set_true(x, y - 1, Direction.SOUTH)
                safe_set_true(x, y, Direction.NORTH)
            elif dir == Direction.WEST:
                safe_set_true(x - 1, y - 1, Direction.SOUTH)
                safe_set_true(x - 1, y, Direction.NORTH)

        for y in range(config.height + 1):
            for x in range(config.width + 1):
                dir = dirs[y][x]
                set_values(x, y, dir)

        # TODO: add 42 if it fits

        return maze
