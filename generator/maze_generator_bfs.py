# **************************************************************************** #
#                                                                              #
#                                                                              #
#    maze_generator_bfs.py                               ⠊⢉⠆                   #
#                                                        ⠴⠥⠄                   #
#    By: rvolovoy <rvolovoy@student.codam.nl>                en                #
#                                                             ⡠⢺⠀⡎⠉⡆           #
#    Created: 2026/12/07 19:31:13 by rvolovoy                 ⠉⠹⠁⠣⠤⠃           #
#    Updated: 2026/12/07 19:41:07 by rvolovoy                                  #
#                                                                              #
# **************************************************************************** #

import random
from collections import deque
from typing import override

from cell import Cell
from config import Config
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

    def __reacheable(self, pos: Vector2) -> list[Direction]:
        out = list[Direction]()
        for dir in Direction:
            if self.maze.neighbor(pos, dir.as_vector()) != None:
                out.append(dir)

        self.random.shuffle(out)
        # if len(out) > 2:
        #     out.pop()
        return out

    def run(self, entry: Vector2) -> None:
        queue = deque([entry])
        visited = set[Vector2]()
        visited.add(entry)

        while queue:
            pos = queue.popleft()
            for direction in self.__reacheable(pos):
                next_pos = pos + direction.as_vector()
                if next_pos not in visited:
                    visited.add(next_pos)
                    # print(f"CONNECTING {pos}, {direction}:\n{self.maze}\n")
                    self.__connect_cells(pos, direction.as_vector())
                    queue.append(next_pos)

            # run for each of the directions the cell has which is inside the
            # bounds

    def __connect_cells(self, position: Vector2, dir_vec: Vector2) -> None:
        # break the wall on this cell
        self.maze.get_cell(position).set_direction(
            Direction.from_vector(dir_vec), False
        )

        # break the wall on the next cell
        self.maze.get_neighbor_must(position, dir_vec).set_direction(
            Direction.from_vector(-dir_vec), False
        )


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
    def generate_grid(self, config: Config) -> Grid:
        maze = Grid.from_size(
            width=config.width,
            height=config.height,
            initial_value=Cell(True, True, True, True),
        )
        dfs = Bfs(maze, 1)
        # middle point please
        middle = Vector2(config.width // 2, config.height // 2)
        dfs.run(middle)

        # set_maze_walls(maze, True)

        return maze

    # def __dfs(self, maze: Grid, visited: Grid)
