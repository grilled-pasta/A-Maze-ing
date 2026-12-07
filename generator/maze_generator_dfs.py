from typing import override

from direction import Direction
from vector2 import Vector2

from .maze_generator import MazeGenerator


class MazeGeneratorDfs(MazeGenerator):
    @override
    def _generate(self) -> None:
        self._fill_the_grid()
        visited = set[Vector2]()

        def visit_random(pos: Vector2) -> None:
            visited.add(pos)
            for direction in self.__reacheable(pos):
                next_pos = pos + direction.as_vector()
                if next_pos not in visited:
                    # print(f"CONNECTING {pos}, {direction}:\n{self._grid}\n")
                    self._connect_cells(pos, direction.as_vector())
                    visit_random(next_pos)

        visit_random(self._entry)

    def __reacheable(self, pos: Vector2) -> list[Direction]:
        out = list[Direction]()
        for dir in Direction:
            if self._grid.neighbor(pos, dir.as_vector()) != None:
                out.append(dir)

        self._random.shuffle(out)
        # if len(out) > 2:
        #     out.pop()
        return out
