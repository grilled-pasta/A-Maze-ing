from direction import Direction
from maze import Maze
from vector2 import Vector2


class ValidationException(Exception):
    def __init__(self, error: str) -> None:
        self.message = f"invalid maze: {error}"
        super().__init__(self.message)


class MazeValidator:
    @staticmethod
    def all(maze: Maze, perfect: bool) -> None:
        """Validates the maze completely"""
        MazeValidator.entry_exit_position(maze)
        MazeValidator.external_borders(maze)
        MazeValidator.coherency(maze)
        MazeValidator.full_connectivity(maze)
        MazeValidator.open_areas(maze)
        MazeValidator.visible_42(maze)
        if perfect:
            MazeValidator.perfect_one_path(maze)
        else:
            MazeValidator.non_perfect_open_corridors(maze)
            MazeValidator.non_perfect_two_independet_routes(maze)
            MazeValidator.non_perfect_no_dead_ends(maze)

    @staticmethod
    def entry_exit_position(maze: Maze) -> None:
        """Entry and exit exist and are different, inside the maze bounds."""
        if maze.entry == maze.exit:
            raise ValidationException("same entry and exit")

        def check_bounds(vec: Vector2, name: str) -> None:
            if (
                vec.x < 0
                or vec.x > maze.grid.get_width()
                or vec.y < 0
                or vec.y > maze.grid.get_height()
            ):
                raise ValidationException(f"invalid {name} position")

        check_bounds(maze.entry, "entry")
        check_bounds(maze.exit, "exit")

    @staticmethod
    def full_connectivity(maze: Maze) -> None:
        """The structure ensures full connectivity and no isolated cells
        (except the ’42’ pattern, see below)."""

        visited = set[Vector2]()

        # mark the 42 as visited
        for pos, cell in maze.grid:
            if cell.is_solid():
                visited.add(pos)

        # crawl all position with dfs
        def visit(pos: Vector2) -> None:
            visited.add(pos)
            for next_pos in MazeValidator.__reacheable_neighbors(maze, pos):
                if next_pos not in visited:
                    visited.add(pos)
                    visit(next_pos)

        visit(maze.entry)

        # check that everything was visited
        if len(visited) != maze.grid.get_width() * maze.grid.get_height():
            raise ValidationException("not fully connected")

    @staticmethod
    def __reacheable_neighbors(maze: Maze, pos: Vector2) -> list[Vector2]:
        out = list[Vector2]()
        for dir in Direction:
            n = maze.grid.get_neighbor(pos, dir)
            if n != None and not n.is_solid():
                out.append(pos + dir.value)
        return out

    @staticmethod
    def external_borders(maze: Maze) -> None:
        """There must be walls at the external borders."""

        # check north
        for _, cell in maze.grid.row(0):
            if cell.north == False:
                raise ValidationException("missing north border")
        # check south
        for _, cell in maze.grid.row(-1):
            if cell.south == False:
                raise ValidationException("missing south border")
        # check west
        for _, cell in maze.grid.column(0):
            if cell.west == False:
                raise ValidationException("missing south border")
        # check east
        for _, cell in maze.grid.column(-1):
            if cell.east == False:
                raise ValidationException("missing south border")

    @staticmethod
    def coherency(maze: Maze) -> None:
        """each neighbouring cell must have the same wall if any."""
        grid = maze.grid
        for pos, cell in grid:
            for dir, has_wall in cell.directions():
                n = grid.get_neighbor(pos, dir)
                if has_wall and n is not None and not n.has_direction(-dir):
                    raise ValidationException(
                        f"invalid {dir} to {-dir} border: {pos}, cell {cell}, "
                        f"neighbor {n}"
                    )

    @staticmethod
    def open_areas(maze: Maze) -> None:
        """The maze can't have large open areas. 2x3 or 3x2 is fine, but never
        3x3"""
        for pos, cell in maze.grid:
            found_walls = 0
            for dir, has_wall in cell.directions():
                # any wall at the center is not 3x3
                if has_wall:
                    found_walls += 1
                    break
                n = maze.grid.get_neighbor_must(pos, dir)
                # no neighbor adjacent walls make it 3x3
                found_walls += n.has_direction(dir.rotate(1))
                found_walls += n.has_direction(dir.rotate(-1))
            if found_walls == 0:
                raise ValidationException(f"Not a 3x3: center {pos}")

    @staticmethod
    def visible_42(maze: Maze) -> None:
        """The maze must contain a visible “42” drawn by several fully closed
        cells. This only applies when the size is sufficient"""
        # TODO
        # must declare the minimum size
        pass

    @staticmethod
    def perfect_one_path(maze: Maze) -> None:
        """The maze must contain exactly one path between the entry and the
        exit. And it must be a perfect maze: no loops at all"""
        # TODO
        pass

    @staticmethod
    def non_perfect_open_corridors(maze: Maze) -> None:
        """The four corners and the centre are open corridors (the ghosts and
        super-pac-gums sit in the corners, the player starts in the centre"""
        # TODO
        pass

    @staticmethod
    def non_perfect_two_independet_routes(maze: Maze) -> None:
        """It offers at least two independent routes (loops), so that a chased
        player always has an alternative"""
        # TODO
        pass

    @staticmethod
    def non_perfect_no_dead_ends(maze: Maze) -> None:
        """A board with no dead-end at all is the ideal and is rewarded as a
        bonus"""
        # TODO
        pass
