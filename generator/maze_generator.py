from abc import ABC, abstractmethod

from config import Config
from grid import Grid


class MazeGenerator(ABC):
    @abstractmethod
    def generate_grid(self, config: Config) -> Grid:
        pass
