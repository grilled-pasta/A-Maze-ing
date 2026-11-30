from abc import ABC, abstractmethod

from typing_extensions import override

from config import Config
from maze import Direction, Maze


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


class BorderedMazeGenerator(MazeGenerator):
    @override
    def generate_maze(self, config: Config) -> Maze:
        maze = Maze.empty_from_size(
            width=config.width,
            height=config.height,
            entry=config.entry,
            exit=config.exit,
        )

        for _, _, cell in maze.row(0):
            cell.north = True
        for _, _, cell in maze.row(-1):
            cell.south = True
        for _, _, cell in maze.column(0):
            cell.west = True
        for _, _, cell in maze.column(-1):
            cell.east = True

        return maze


class OriginShiftMazeGenerator(MazeGenerator):
    def __init__(self, iteration_scale: int = 10):
        self.iteration_scale = iteration_scale

    @override
    def generate_maze(self, config: Config) -> Maze:

        size: tuple[int, int] = (config.height, config.width)
        origin: tuple[int, int] = (config.height, config.width)
        nodes = [
            [Direction.EAST for _ in range(size[1] + 1)]
            for _ in range(size[0] + 1)
        ]

        for y in range(size[0] + 1):
            nodes[y][size[1]] = Direction.SOUTH

        iterations = config.width * config.height * self.iteration_scale
        direction: Direction = Direction.WEST
        for i in range(iterations):
            # move to the last direction
            # print("y", origin[0], "x", origin[1], "setting to", direction)
            nodes[origin[0]][origin[1]] = direction
            vector = direction.vector_tuple()
            origin = (origin[0] + vector[0], origin[1] + vector[1])
            # pick a valid random direction
            while True:
                direction = Direction.random()
                dest = (
                    origin[0] + direction.vector_tuple()[0],
                    origin[1] + direction.vector_tuple()[1],
                )
                # print(
                #     "testing direction",
                #     direction,
                #     "i",
                #     i,
                # )
                if (
                    dest[0] >= 0
                    and dest[1] >= 0
                    and dest[0] < size[0]
                    and dest[1] < size[1]
                ):
                    break

        # Move origin to the needed direction, modifying the walls

        # Pick a random direction (possible)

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
                dir = nodes[y][x]
                set_values(x, y, dir)

        # TODO: add 42 if it fits

        return maze
