# **************************************************************************** #
#                                                                              #
#                                                                              #
#    maze_generator_bfs.py                               ⠊⢉⠆                   #
#                                                        ⠴⠥⠄                   #
#    By: rvolovoy <rvolovoy@student.codam.nl>                en                #
#                                                             ⡠⢺⠀⡎⠉⡆           #
#    Created: 2026/12/07 19:31:13 by rvolovoy                 ⠉⠹⠁⠣⠤⠃           #
#    Updated: 2026/12/07 20:17:06 by rvolovoy                                  #
#                                                                              #
# **************************************************************************** #

import random
from collections import deque
from typing import override

from cell import Cell
from direction import Direction
from grid import Grid
from vector2 import Vector2

from .maze_generator import MazeGenerator


def get_span_dir(self: Cell) -> Direction | None:
    if self.north:
        return Direction.NORTH
    if self.east:
        return Direction.EAST
    if self.south:
        return Direction.SOUTH
    if self.west:
        return Direction.WEST
    return None


def set_span_dir(self: Cell, dir: Direction) -> None:
    self.north = False
    self.east = False
    self.south = False
    self.west = False
    match dir:
        case Direction.NORTH:
            self.north = True
        case Direction.EAST:
            self.east = True
        case Direction.SOUTH:
            self.south = True
        case Direction.WEST:
            self.west = True


class Bfs:
    def __init__(self, maze: Grid, seed: int) -> None:
        self.maze = maze
        self.random = random.Random(seed)


def set_maze_walls(maze: Grid, value: bool) -> None:
    for _, cell in maze.row(0):
        cell.north = value
    for _, cell in maze.row(-1):
        cell.south = value
    for _, cell in maze.column(0):
        cell.west = value
    for _, cell in maze.column(-1):
        cell.east = value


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
