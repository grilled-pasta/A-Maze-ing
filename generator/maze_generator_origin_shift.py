from typing import override

from direction import Direction
from generator import MazeGenerator
from generator.maze_generator import apply_42_on_spanning_tree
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

        apply_42_on_spanning_tree(self._grid.get_size_vector(), nodes)
        nodes[-1][-1] = None

        iterations = self._size.x * self._size.y * iteration_scale

        direction: Direction = Direction.WEST
        for _ in range(iterations):
            # shift the origin
            nodes[origin.y][origin.x] = direction
            vector = direction.as_vector()
            origin += vector
            nodes[origin.y][origin.x] = None

            # go to a random valid direction
            while True:
                direction = Direction.random(self._random)
                n = self._grid.neighbor(origin, direction.as_vector())
                if n != None and not n.is_solid():
                    break

        self._nodes_to_grid(nodes)

    def _nodes_to_grid(self, nodes: list[list[Direction | None]]) -> None:
        self._fill_the_grid()

        # break out the connections
        for y in range(self._size.y):
            for x in range(self._size.x):
                direction = nodes[y][x]
                if direction is not None:
                    pos = Vector2(x, y)
                    neighbor = self._grid.get_neighbor_must(
                        pos, direction.as_vector()
                    )
                    self._grid.set_cell_direction(pos, direction, False)
                    neighbor.set_direction(-direction, False)

        self._border_the_grid()
