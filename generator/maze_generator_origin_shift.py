from typing import override

from direction import Direction
from generator import MazeGenerator
from vector2 import Vector2


class MazeGeneratorOriginShift(MazeGenerator):
    """Source https://www.youtube.com/watch?v=zbXKcDVV4G0"""

    @override
    def _generate(self) -> None:
        iteration_scale = 10

        origin = self._size.copy() - Vector2(1, 1)
        nodes: list[list[Direction | None]] = [
            [Direction.EAST for _ in range(self._size.x)]
            for _ in range(self._size.y)
        ]

        for y in range(self._size.y):
            nodes[y][-1] = Direction.SOUTH

        nodes[-1][-1] = None

        # iterations = 10
        iterations = self._size.x * self._size.y * iteration_scale

        direction: Direction = Direction.WEST
        for _ in range(iterations):
            # move it
            print("moving it", "origin", origin, "dir", direction)
            nodes[origin.y][origin.x] = direction
            vector = direction.as_vector()
            origin += vector
            nodes[origin.y][origin.x] = None

            # go to a random direction
            while True:
                prev = direction
                direction = Direction.random(self._random)
                if prev == direction:
                    continue
                dest = origin + direction.as_vector()
                if Vector2.zero() <= dest < self._size:
                    print("picked random direction", direction)
                    break

        self._nodes_to_grid(nodes)

    def _nodes_to_grid(self, nodes: list[list[Direction | None]]) -> None:
        # first pass. create walls
        def pass0(pos: Vector2, dir: Direction) -> None:
            if dir == Direction.NORTH or dir == Direction.SOUTH:
                self._grid.set_cell_direction(pos, Direction.EAST, True)
                self._grid.set_cell_direction(pos, Direction.WEST, True)
            elif dir == Direction.EAST or dir == Direction.WEST:
                self._grid.set_cell_direction(pos, Direction.NORTH, True)
                self._grid.set_cell_direction(pos, Direction.SOUTH, True)

        # second pass. break in the direciton
        def pass1(pos: Vector2, dir: Direction) -> None:
            # print("pass1", "x", pos.x, "y", pos.y, "dir", dir)

            # blow is not needed!
            # self._grid.set_cell_direction(pos, dir, False)
            self._grid.get_neighbor_must(pos, dir.as_vector()).set_direction(
                -dir, False
            )
            # print("dir", self._grid.get_cell(pos))

        for y in range(self._size.y):
            for x in range(self._size.x):
                dir = nodes[y][x]
                if dir:
                    pass0(Vector2(x, y), dir)

        for y in range(self._size.y):
            for x in range(self._size.x):
                dir = nodes[y][x]
                if dir:
                    pass1(Vector2(x, y), dir)

        self._border_the_grid()
