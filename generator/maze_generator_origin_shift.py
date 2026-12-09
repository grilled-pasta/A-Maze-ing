from typing import override

from direction import Direction
from generator import MazeGenerator
from generator.maze_generator import apply_42_on_spanning_tree
from vector2 import Vector2


class MazeGeneratorOriginShift(MazeGenerator):
    """Source https://www.youtube.com/watch?v=zbXKcDVV4G0"""

    @override
    def _generate(self) -> None:
        # need lots of iterations, as around 2 it gets stuck
        iteration_scale = 30

        origin = self._size.copy() - Vector2(1, 1)
        nodes: list[list[Direction | None]] = [
            [Direction.EAST for _ in range(self._size.x)]
            for _ in range(self._size.y)
        ]

        for y in range(self._size.y):
            nodes[y][-1] = Direction.SOUTH

        apply_42_on_spanning_tree(self._grid.get_size_vector(), nodes)
        nodes[origin.y][origin.x] = None

        iterations = self._size.x * self._size.y * iteration_scale

        direction: Direction = Direction.WEST
        for _ in range(iterations):
            # go to a random valid direction
            while True:
                direction = Direction.random(self._random)
                n = self._grid.get_neighbor(origin, direction)
                if n != None and not n.is_solid():
                    break
            # shift the origin
            nodes[origin.y][origin.x] = direction
            origin += direction.value
            nodes[origin.y][origin.x] = None

        self._nodes_to_grid(nodes)

    def _nodes_to_grid(self, nodes: list[list[Direction | None]]) -> None:
        self._fill_the_grid()

        # break out the connections
        for y in range(self._size.y):
            for x in range(self._size.x):
                direction = nodes[y][x]
                if direction is not None:
                    pos = Vector2(x, y)
                    cell = self._grid.get_cell(pos)
                    neighbor = self._grid.get_neighbor_must(pos, direction)
                    if neighbor.is_solid():
                        raise Exception(
                            f"Solid neighbor pos {pos}, dir {direction} cell {cell}, nei {neighbor}"
                        )

                    cell.set_wall(direction, False)
                    neighbor.set_wall(-direction, False)

        self._border_the_grid()
