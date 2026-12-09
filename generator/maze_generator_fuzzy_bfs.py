# **************************************************************************** #
#                                                                              #
#                                                                              #
#    maze_generator_fuzzy_bfs.py                         ⠊⢉⠆                   #
#                                                        ⠴⠥⠄                   #
#    By: rvolovoy <rvolovoy@student.codam.nl>                en                #
#                                                             ⡠⢺⠀⡎⠉⡆           #
#    Created: 2026/12/07 19:31:13 by rvolovoy                 ⠉⠹⠁⠣⠤⠃           #
#    Updated: 2026/12/09 15:08:01 by rvolovoy                                  #
#                                                                              #
# **************************************************************************** #

from collections import deque
from typing import override

from direction import Direction
from vector2 import Vector2

from .maze_generator import MazeGenerator


class MazeGeneratorFuzzyBfs(MazeGenerator):
    @override
    def _generate(self) -> None:
        self._fill_the_grid()
        # middle point please
        start = Vector2(self._size.x // 2, self._size.y // 2)
        missing = set[Vector2]()
        for pos, _ in self._grid:
            missing.add(pos)
        self._fuzzy_bfs(start, missing)
        while len(missing) > 0:
            pos = missing.pop()
            self._break_one(pos)

    def _fuzzy_bfs(self, start: Vector2, missing: set[Vector2]) -> None:
        queue = deque([start])
        missing.remove(start)

        while queue:
            pos = queue.popleft()
            for direction in self.__reacheable(pos):
                next_pos = pos + direction.as_vector()
                if next_pos in missing:
                    missing.remove(next_pos)
                    # print(f"CONNECTING {pos}, {direction}:\n{self.maze}\n")
                    self._connect_cells(pos, direction.as_vector())
                    queue.append(next_pos)

    def _break_one(self, pos: Vector2) -> None:
        for direction in self.__reacheable(pos):
            if self._grid.get_cell(pos).has_direction(direction):
                self._connect_cells(pos, direction.as_vector())
                return

    def __reacheable(self, pos: Vector2) -> list[Direction]:
        out = list[Direction]()
        for dir in Direction:
            n = self._grid.neighbor(pos, dir.as_vector())
            if n != None and not n.is_solid():
                out.append(dir)

        self._random.shuffle(out)
        if len(out) > 2:
            out.pop()
        return out
