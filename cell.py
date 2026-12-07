from typing import override

from direction import Direction


class Cell:
    """Represent a single cell with 4 possible wall directions.
    When all 4 walls are true, this cell is considered a 42 letter"""

    def __init__(
        self,
        north: bool = False,
        east: bool = False,
        south: bool = False,
        west: bool = False,
    ) -> None:
        self.north = north
        self.east = east
        self.south = south
        self.west = west

    def copy(self) -> "Cell":
        """Returns a copy of the cell"""
        return Cell(self.north, self.east, self.south, self.west)

    @classmethod
    def letter(cls) -> "Cell":
        return cls(True, True, True, True)

    def has_direction(self, dir: Direction) -> bool:
        match dir:
            case Direction.NORTH:
                return self.north
            case Direction.EAST:
                return self.east
            case Direction.SOUTH:
                return self.south
            case Direction.WEST:
                return self.west

    def set_direction(self, dir: Direction, value: bool) -> None:
        match dir:
            case Direction.NORTH:
                self.north = value
            case Direction.EAST:
                self.east = value
            case Direction.SOUTH:
                self.south = value
            case Direction.WEST:
                self.west = value

    def set_to_42_letter(self) -> None:
        self.north = True
        self.east = True
        self.south = True
        self.west = True

    def is_letter(self) -> bool:
        return self.north and self.east and self.south and self.west

    @override
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Cell):
            return NotImplemented
        return (
            self.north == other.north
            and self.east == other.east
            and self.south == other.south
            and self.west == other.west
        )

    @override
    def __str__(self) -> str:
        if self.is_letter():
            return "LLLL"
        out: list[str] = ["-", "-", "-", "-"]
        if self.north:
            out[0] = "N"
        if self.east:
            out[1] = "E"
        if self.south:
            out[2] = "S"
        if self.west:
            out[3] = "W"
        return "".join(out)

    @override
    def __repr__(self) -> str:
        return self.__str__()
