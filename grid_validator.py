from direction import Direction
from grid import Grid
from vector2 import Vector2


class ValidationException(Exception):
    def __init__(self, error: str) -> None:
        self.message = f"invalid grid: {error}"
        super().__init__(self.message)


class GridValidator:
    @staticmethod
    def all(grid: Grid, perfect: bool) -> None:
        """Validates the grid completely"""
        GridValidator.external_borders(grid)
        GridValidator.coherency(grid)
        GridValidator.connectivity(grid)
        GridValidator.open_areas(grid)
        GridValidator.visible_42(grid)
        if perfect:
            GridValidator.perfect_one_path(grid)
        else:
            GridValidator.non_perfect_open_corridors(grid)
            GridValidator.non_perfect_two_independet_routes(grid)
            GridValidator.non_perfect_no_dead_ends(grid)

    @staticmethod
    def connectivity(grid: Grid) -> None:
        """The structure ensures full connectivity and no isolated cells
        (except the ’42’ pattern, see below)."""

        visited = set[Vector2]()

        # mark the 42 as visited
        for pos, cell in grid:
            if cell.is_solid():
                visited.add(pos)

        # crawl all reachable position with dfs
        def visit(pos: Vector2) -> None:
            visited.add(pos)
            cell = grid.get_cell(pos)
            for dir, has_wall in cell.directions():
                if has_wall:
                    continue
                next_pos = pos + dir.value
                if next_pos not in visited:
                    visit(next_pos)

        # visit first non-solid cell
        for pos, cell in grid:
            if not cell.is_solid():
                visit(pos)
                break

        if len(visited) != grid.get_width() * grid.get_height():
            raise ValidationException("not fully connected")

    @staticmethod
    def external_borders(grid: Grid) -> None:
        """There must be walls at the external borders."""

        # check north
        for _, cell in grid.row(0):
            if cell.north == False:
                raise ValidationException("missing north border")
        # check south
        for _, cell in grid.row(-1):
            if cell.south == False:
                raise ValidationException("missing south border")
        # check west
        for _, cell in grid.column(0):
            if cell.west == False:
                raise ValidationException("missing south border")
        # check east
        for _, cell in grid.column(-1):
            if cell.east == False:
                raise ValidationException("missing south border")

    @staticmethod
    def coherency(grid: Grid) -> None:
        """each neighbouring cell must have the same wall if any."""
        for pos, cell in grid:
            for dir, has_wall in cell.directions():
                n = grid.get_neighbor(pos, dir)
                if has_wall and n is not None and not n.has_wall(-dir):
                    raise ValidationException(
                        f"invalid {dir} to {-dir} border: {pos}, cell {cell}, "
                        f"neighbor {n}"
                    )

    @staticmethod
    def open_areas(grid: Grid) -> None:
        """The grid can't have large open areas. 2x3 or 3x2 is fine, but never
        3x3"""
        for pos, cell in grid:
            found_walls = 0
            for dir, has_wall in cell.directions():
                # any wall at the center is not 3x3
                if has_wall:
                    found_walls += 1
                    break
                n = grid.get_neighbor_must(pos, dir)
                # no neighbor adjacent walls make it 3x3
                found_walls += n.has_wall(dir.rotate(1))
                found_walls += n.has_wall(dir.rotate(-1))
            if found_walls == 0:
                raise ValidationException(f"Not a 3x3: center {pos}")

    @staticmethod
    def visible_42(grid: Grid) -> None:
        """The grid must contain a visible “42” drawn by several fully closed
        cells. This only applies when the size is sufficient"""
        # TODO
        # must declare the minimum size
        pass

    @staticmethod
    def perfect_one_path(grid: Grid) -> None:
        """The grid must contain exactly one path between the entry and the
        exit. And it must be a perfect grid: no loops at all"""
        visited = set[Vector2]()

        # crawl all reachable position with dfs
        def visit(pos: Vector2, from_dir: Direction | None) -> None:
            visited.add(pos)
            cell = grid.get_cell(pos)
            for dir, has_wall in cell.directions():
                # do not check behind
                if from_dir == -dir:
                    continue
                if has_wall:
                    continue
                next_pos = pos + dir.value
                if next_pos in visited:
                    raise ValidationException("loops detected")
                visit(next_pos, dir)

        # visit first non-solid cell
        for pos, cell in grid:
            if not cell.is_solid():
                visit(pos, None)
                break

    @staticmethod
    def non_perfect_open_corridors(grid: Grid) -> None:
        """The four corners and the centre are open corridors (the ghosts and
        super-pac-gums sit in the corners, the player starts in the centre"""
        # TODO
        pass

    @staticmethod
    def non_perfect_two_independet_routes(grid: Grid) -> None:
        """It offers at least two independent routes (loops), so that a chased
        player always has an alternative"""
        # TODO
        pass

    @staticmethod
    def non_perfect_no_dead_ends(grid: Grid) -> None:
        """A board with no dead-end at all is the ideal and is rewarded as a
        bonus"""
        # TODO
        pass
