import random
from abc import ABC, abstractmethod

from cell import Cell
from direction import Direction
from grid import Grid
from vector2 import Vector2


class GeneratorConfig:
    def __init__(
        self, size: Vector2, entry: Vector2, exit: Vector2, seed: int = 0
    ) -> None:
        pass


class MazeGenerator(ABC):
    def __init__(
        self,
        size: Vector2,
        entry: Vector2,
        exit: Vector2,
        seed: int = 0,
    ) -> None:
        self._size = size
        self._entry = entry
        self._exit = exit
        self._grid = Grid.from_size(size.x, size.y, Cell())
        self._random = random.Random(seed)

    @classmethod
    def minimal(cls, size: Vector2, seed: int = 0) -> MazeGenerator:
        return cls(size, Vector2.zero(), size - Vector2(1, 1))

    def _border_the_grid(self) -> None:
        for _, cell in self._grid.row(0):
            cell.north = True
        for _, cell in self._grid.row(-1):
            cell.south = True
        for _, cell in self._grid.column(0):
            cell.west = True
        for _, cell in self._grid.column(-1):
            cell.east = True

    def _fill_the_grid(self) -> None:
        for _, cell in self._grid:
            cell.north = True
            cell.east = True
            cell.south = True
            cell.west = True

    def _connect_cells(self, pos: Vector2, dir_vec: Vector2) -> None:
        """connects the cells by breaking the walls"""
        # break the wall on this cell
        self._grid.get_cell(pos).set_direction(
            Direction.from_vector(dir_vec), False
        )

        # break the wall on the next cell
        self._grid.get_neighbor_must(pos, dir_vec).set_direction(
            Direction.from_vector(-dir_vec), False
        )

    def generate(self) -> Grid:
        self._generate()
        return self._grid

    @abstractmethod
    def _generate(self) -> None:
        pass
