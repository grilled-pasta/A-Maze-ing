from abc import ABC

from maze import Maze


class SolverException(Exception):
    pass


class Solver(ABC):
    def __init__(self, maze: Maze) -> None:
        self.maze = maze
        if len(self.maze.solution) > 0:
            raise SolverException("already solved?")

    def _solve(self) -> None:
        pass

    def solve(self) -> None:
        if len(self.maze.solution) > 0:
            raise SolverException("already solved?")
        self._solve()
        # can test if solution is correct
        if len(self.maze.solution) == 0:
            raise SolverException("could not solve")
