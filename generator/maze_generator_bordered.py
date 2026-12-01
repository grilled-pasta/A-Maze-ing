from typing import override

from config import Config
from generator.maze_generator import MazeGenerator
from grid import Grid


class MazeGeneratorBordered(MazeGenerator):
    @override
    def generate_grid(self, config: Config) -> Grid:
        maze = Grid.from_size(
            width=config.width,
            height=config.height,
        )

        for _, cell in maze.row(0):
            cell.north = True
        for _, cell in maze.row(-1):
            cell.south = True
        for _, cell in maze.column(0):
            cell.west = True
        for _, cell in maze.column(-1):
            cell.east = True

        return maze
