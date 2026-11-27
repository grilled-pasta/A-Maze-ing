from config import Config
from maze import Maze


class MazeGenerator:
    def __init__(self, config: Config) -> None:
        self.config = config

    def generate_maze(self) -> Maze:
        maze = Maze(self.config)

        # create a path
        cell = maze.cell(0, 0)
        print(f"cell is {cell}")
        print(f"next cell is {maze.cell(30, 0)}")

        return maze
