import random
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


class Dfs:
    def __init__(self, maze: Grid, seed: int) -> None:
        self.maze = maze
        # TODO: hacky span tree cell wrapper
        # spanning tree
        # https://en.wikipedia.org/wiki/Spanning_tree
        self.span = Grid.from_size(maze.get_width(), maze.get_height(), Cell())
        self.random = random.Random(seed)

    def run(self, entry: Vector2) -> None:
        self.visit_random(entry)

    def __is_candidate(self, position: Vector2, direction: Direction) -> bool:
        # cell = self.maze.get_cell(position)
        # if not cell.has_direction(direction):
        #     return False
        neighbor = self.span.neighbor(position, direction.as_vector())
        if neighbor is None:
            return False
        return get_span_dir(neighbor) == None

    def __get_candidates(self, pos: Vector2) -> list[Direction]:
        candidates: list[Direction] = []

        def append_if_candidate(dir: Direction) -> None:
            if self.__is_candidate(pos, dir):
                candidates.append(dir)

        append_if_candidate(Direction.NORTH)
        append_if_candidate(Direction.EAST)
        append_if_candidate(Direction.SOUTH)
        append_if_candidate(Direction.WEST)
        return candidates

    def __connect_cells(self, position: Vector2, dir_vec: Vector2) -> None:
        # break the wall on this cell
        self.maze.get_cell(position).set_direction(
            Direction.from_vector(dir_vec), False
        )

        # break the wall on the next cell
        self.maze.get_neighbor_must(position, dir_vec).set_direction(
            Direction.from_vector(-dir_vec), False
        )

        set_span_dir(
            self.span.get_cell(position), Direction.from_vector(dir_vec)
        )

    def visit_random(self, position: Vector2) -> None:

        # which positions can we visit next?
        candidates = self.__get_candidates(position)
        if len(candidates) == 0:
            # TODO: hacky hack... need to block self...
            set_span_dir(
                self.span.get_cell(position),
                Direction.NORTH,
            )
        self.random.shuffle(candidates)
        for direction in candidates:
            if self.__is_candidate(position, direction):
                # print(f"VISING {position}, cand {candidates}:\n{self.maze}\n")
                vec = direction.as_vector()
                self.__connect_cells(position, vec)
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
