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


stencil = """
o   ooo
o     o
ooo ooo
  o o  
  o ooo"""
stencil_size = Vector2(7, 5)
# how much extra space is needed
stencil_buffer = Vector2(5, 5)


def apply_42_on_spanning_tree(
    grid_size: Vector2, tree: list[list[Direction | None]]
) -> None:
    if grid_size < stencil_size + stencil_buffer:
        return
    start_x = (grid_size.x - stencil_size.x) // 2
    start_y = (grid_size.y - stencil_size.y) // 2
    start_pos = Vector2(start_x, start_y)
    for y, row in enumerate(stencil[1:].split("\n")):
        for x, value in enumerate(row):
            if value == "o":
                end_pos = start_pos + Vector2(x, y)
                tree[end_pos.y][end_pos.x] = None


# FIXME: what if the start is at the same position as the solid wall?
def apply_42(grid: Grid) -> None:
    grid_size = grid.get_size_vector()
    if grid_size < stencil_size + stencil_buffer:
        return
    start_x = (grid_size.x - stencil_size.x) // 2
    start_y = (grid_size.y - stencil_size.y) // 2
    start_pos = Vector2(start_x, start_y)
    for y, row in enumerate(stencil[1:].split("\n")):
        for x, value in enumerate(row):
            if value == "o":
                grid.get_cell(start_pos + Vector2(x, y)).set_to_solid()

    # for char in stencil[1:]:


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
        apply_42(self._grid)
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
