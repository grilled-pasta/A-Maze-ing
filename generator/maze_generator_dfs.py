from typing import override

from cell import Cell
from config import Config
from grid import Grid

from .maze_generator import MazeGenerator


class MazeGeneratorDfs(MazeGenerator):
    @override
    def generate_grid(self, config: Config) -> Grid:
        maze = Grid.from_size(
            width=config.width,
            height=config.height,
            initial_value=Cell(True, True, True, True),
        )

        return maze
