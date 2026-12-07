import random
from typing import override

from cell import Cell
from config import Config
from direction import Direction
from grid import Grid
from vector2 import Vector2

from .maze_generator import MazeGenerator


class Dfs:
    def __init__(self, maze: Grid, seed: int) -> None:
        self.maze = maze
        # hacky: using north as visited flag...
        # TODO: bring back generic
        self.visited = Grid.from_size(
            maze.get_width(), maze.get_height(), Cell()
        )
        self.random = random.Random(seed)

    def run(self, entry: Vector2) -> None:
        self.visit_random(entry)

    def __is_candidate(self, position: Vector2, direction: Direction) -> bool:
        # cell = self.maze.get_cell(position)
        # if not cell.has_direction(direction):
        #     return False
        neighbor = self.visited.neighbor(position, direction.as_vector())
        if neighbor is None:
            return False
        # not visited is a candidate
        return not neighbor.north

    # def __get_candidates(self, pos: Vector2) -> list[Direction]:
    #     candidates: list[Direction] = []
    #
    #     def append_if_candidate(dir: Direction) -> None:
    #         if self.__is_candidate(pos, dir):
    #             candidates.append(dir)
    #
    #     append_if_candidate(Direction.NORTH)
    #     append_if_candidate(Direction.EAST)
    #     append_if_candidate(Direction.SOUTH)
    #     append_if_candidate(Direction.WEST)
    #     return candidates

    def __visited_count(self, pos: Vector2) -> int:
        count = 0

        def was_visited(dir: Direction) -> int:
            neighbor = self.visited.neighbor(pos, dir.as_vector())
            if neighbor is None:
                return False
            return neighbor.north

        count += was_visited(Direction.NORTH)
        count += was_visited(Direction.EAST)
        count += was_visited(Direction.SOUTH)
        count += was_visited(Direction.WEST)

        return count

    def __mark_visited(self, position: Vector2, dir_vec: Vector2) -> None:
        # break the wall on this cell
        self.maze.get_cell(position).set_direction(
            Direction.from_vector(dir_vec), False
        )

        # break the wall on the next cell
        self.maze.get_neighbor_must(position, dir_vec).set_direction(
            Direction.from_vector(-dir_vec), False
        )

        # mark as visited
        self.visited.get_cell(position).set_direction(Direction.NORTH, True)

    def visit_random(self, position: Vector2) -> None:

        # which positions can we visit next?
        candidates: list[Direction] = [
            Direction.NORTH,
            Direction.EAST,
            Direction.SOUTH,
            Direction.WEST,
        ]

        self.random.shuffle(candidates)
        for direction in candidates:
            if self.__visited_count(position) > 2:
                return
            if self.__is_candidate(position, direction):
                # print(f"VISING {position}, cand {candidates}:\n{self.maze}\n")
                vec = direction.as_vector()
                self.__mark_visited(position, vec)
                # print(f"VISING {position}, going {direction}:\n{self.maze}\n")
                self.visit_random(position + direction.as_vector())


def set_maze_walls(maze: Grid, value: bool) -> None:
    for _, cell in maze.row(0):
        cell.north = value
    for _, cell in maze.row(-1):
        cell.south = value
    for _, cell in maze.column(0):
        cell.west = value
    for _, cell in maze.column(-1):
        cell.east = value


class MazeGeneratorDfs(MazeGenerator):
    @override
    def generate_grid(self, config: Config) -> Grid:
        maze = Grid.from_size(
            width=config.width,
            height=config.height,
            initial_value=Cell(True, True, True, True),
        )
        dfs = Dfs(maze, 1)
        dfs.run(Vector2.from_tuple(config.entry))

        # set_maze_walls(maze, True)

        return maze

    # def __dfs(self, maze: Grid, visited: Grid)
