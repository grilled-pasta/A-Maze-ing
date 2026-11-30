from maze import Direction, Maze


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
        if maze.entry == maze.entry:
            raise ValidationException("same entry and exit")
        if (
            maze.entry[0] < 0
            or maze.entry[0] > maze.width
            or maze.entry[1] < 0
            or maze.entry[1] > maze.height
        ):
            raise ValidationException("invalid entry position")

        if (
            maze.exit[0] < 0
            or maze.exit[0] > maze.width
            or maze.exit[1] < 0
            or maze.exit[1] > maze.height
        ):
            raise ValidationException("invalid exit position")

    @staticmethod
    def full_connectivity(maze: Maze) -> None:
        """The structure ensures full connectivity and no isolated cells
        (except the ’42’ pattern, see below)."""

        visited = [
            [False for _ in range(maze.width)] for _ in range(maze.height)
        ]

        # mark the 42 as visited
        for x, y, cell in maze:
            if cell.is_letter:
                visited[y][x] = True

        # TODO: crawl everything...

        # check it
        for y in range(maze.height):
            for x in range(maze.width):
                if visited[y][x] == False:
                    raise ValidationException("not fully connected")

    @staticmethod
    def external_borders(maze: Maze) -> None:
        """There must be walls at the external borders."""

        # check north and south
        for x in range(maze.width):
            if maze.cell(x, 0).north == False:
                raise ValidationException("missing north border")
            if maze.cell(x, maze.height - 1).south == False:
                raise ValidationException("missing south border")

        # check west and east
        for y in range(maze.height):
            if maze.cell(0, y).west == False:
                raise ValidationException("missing west border")
            if maze.cell(maze.width - 1, y).east == False:
                raise ValidationException("missing east border")

    @staticmethod
    def coherency(maze: Maze) -> None:
        """each neighbouring cell must have the same wall if any."""
        for x, y, cell in maze:
            if (
                cell.north
                and (n := maze.neighbor(x, y, Direction.NORTH)) is not None
                and not n.south
            ):
                raise ValidationException(
                    f"invalid north to south border: {x}, {y}"
                )
            if (
                cell.east
                and (n := maze.neighbor(x, y, Direction.EAST)) is not None
                and not n.west
            ):
                raise ValidationException(
                    f"invalid east to west border: {x}, {y}"
                )
            if (
                cell.south
                and (n := maze.neighbor(x, y, Direction.SOUTH)) is not None
                and not n.north
            ):
                raise ValidationException(
                    f"invalid south to north border: {x}, {y}"
                )
            if (
                cell.west
                and (n := maze.neighbor(x, y, Direction.WEST)) is not None
                and not n.east
            ):
                raise ValidationException(
                    f"invalid west to east border: {x}, {y}"
                )

    @staticmethod
    def open_areas(maze: Maze) -> None:
        """The maze can't have large open areas. 2x3 or 3x2 is fine, but never
        3x3"""
        # TODO
        pass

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
