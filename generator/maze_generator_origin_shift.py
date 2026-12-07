# Bad experiment
from typing import override

from direction import Direction
from generator import MazeGenerator
from vector2 import Vector2


class MazeGeneratorOriginShift(MazeGenerator):
    @override
    def _generate(self) -> None:
        iteration_scale = 10

        # size: tuple[int, int] = (config.height, config.width)
        # origin: tuple[int, int] = (config.height, config.width)
        origin = self._size.copy()
        nodes = [
            [Direction.EAST for _ in range(self._size.x + 1)]
            for _ in range(self._size.y + 1)
        ]

        for y in range(self._size.y + 1):
            nodes[y][-1] = Direction.SOUTH

        iterations = self._size.x * self._size.y * iteration_scale
        direction: Direction = Direction.WEST
        for _ in range(iterations):
            # move to the last direction
            # print("y", origin[0], "x", origin[1], "setting to", direction)
            nodes[origin.y][origin.x] = direction
            vector = direction.as_vector()
            origin += vector

            # go a "random direction"
            while True:
                direction = Direction.random(self._random)

                dest = origin + direction.as_vector()
                if Vector2.zero() <= dest <= self._size:
                    break

        def safe_set_true(x: int, y: int, dir: Direction) -> None:
            if x < 0 or x > self._size.x - 1:
                return
            if y < 0 or y > self._size.y - 1:
                return
            self._grid.set_cell_direction(Vector2(x, y), dir, True)

        def set_values(x: int, y: int, dir: Direction) -> None:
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

        for y in range(self._size.y + 1):
            for x in range(self._size.x + 1):
                dir = nodes[y][x]
                set_values(x, y, dir)

        self._border_the_grid()
