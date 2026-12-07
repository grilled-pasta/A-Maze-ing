# **************************************************************************** #
#                                                                              #
#                                                                              #
#    maze_generator_bfs.py                               ⠊⢉⠆                   #
#                                                        ⠴⠥⠄                   #
#    By: rvolovoy <rvolovoy@student.codam.nl>                en                #
#                                                             ⡠⢺⠀⡎⠉⡆           #
#    Created: 2026/12/07 19:31:13 by rvolovoy                 ⠉⠹⠁⠣⠤⠃           #
#    Updated: 2026/12/07 20:21:21 by rvolovoy                                  #
#                                                                              #
# **************************************************************************** #

from collections import deque
from typing import override

from direction import Direction
from vector2 import Vector2

from .maze_generator import MazeGenerator


class MazeGeneratorBfs(MazeGenerator):
    @override
    def _generate(self) -> None:
        self._fill_the_grid()
        # middle point please
        middle = Vector2(self._size.x // 2, self._size.y // 2)

        queue = deque([middle])
        visited = set[Vector2]()
        visited.add(middle)

        while queue:
            pos = queue.popleft()
            for direction in self.__reacheable(pos):
                next_pos = pos + direction.as_vector()
                if next_pos not in visited:
                    visited.add(next_pos)
                    # print(f"CONNECTING {pos}, {direction}:\n{self.maze}\n")
                    self._connect_cells(pos, direction.as_vector())
                    queue.append(next_pos)

            # run for each of the directions the cell has which is inside the
            # bounds

    def __reacheable(self, pos: Vector2) -> list[Direction]:
        out = list[Direction]()
        for dir in Direction:
            if self._grid.neighbor(pos, dir.as_vector()) != None:
                out.append(dir)

        self._random.shuffle(out)
        # if len(out) > 2:
        #     out.pop()
        return out
