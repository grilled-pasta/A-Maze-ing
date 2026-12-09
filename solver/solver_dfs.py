from direction import Direction
from vector2 import Vector2

from .solver import Solver


class SolverDfs(Solver):
    def _solve(self) -> None:
        # TODO: dfs go though and record the solution
        # this should use a spanning tree with single direction basically
        maze = self.maze
        grid = maze.grid
        visited = set[Vector2]()

        def visit(pos: Vector2, solution: list[Direction]) -> None:
            if len(maze.solution) > 0:
                return
            if pos == maze.exit:
                # solved!!!
                maze.solution = solution

            visited.add(pos)
            cell = grid.get_cell(pos)
            for dir, has_wall in cell.directions():
                if has_wall:
                    continue
                next_pos = pos + dir.value
                if next_pos not in visited:
                    new_sol = solution.copy()
                    new_sol.append(dir)
                    visit(next_pos, new_sol)

        visit(maze.entry, [])
