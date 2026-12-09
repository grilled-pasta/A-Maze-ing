from collections.abc import Generator
from typing import override

from direction import Direction


class Cell:
    """Represents a single cell with 4 possible wall directions and a solid
    flag. Check solidity (aka 42 letter) by is_solid."""

    def __init__(
        self,
        north: bool = False,
        east: bool = False,
        south: bool = False,
        west: bool = False,
        solid: bool = False,
    ) -> None:
        self.north = north
        self.east = east
        self.south = south
        self.west = west
        self.solid = solid

    def copy(self) -> Cell:
        """Returns a copy of the cell"""
        return Cell(self.north, self.east, self.south, self.west)

    @classmethod
    def create_solid(cls) -> Cell:
        return cls(True, True, True, True, True)

    def has_direction(self, dir: Direction) -> bool:
        if self.solid:
            return False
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
        if self.solid:
            raise Exception("Cannot set direction on a solid cell")
        match dir:
            case Direction.NORTH:
                self.north = value
            case Direction.EAST:
                self.east = value
            case Direction.SOUTH:
                self.south = value
            case Direction.WEST:
                self.west = value

    def set_to_solid(self) -> None:
        self.north = True
        self.east = True
        self.south = True
        self.west = True
        self.solid = True

    def is_solid(self) -> bool:
        if not self.solid:
            return False
        if not self.north or not self.east or not self.south or not self.west:
            raise Exception("Invalid cell: not fully solid")
        return True

    def directions(self) -> Generator[tuple[Direction, bool]]:
        """Iterates over all directions if it is not solid"""
        if self.is_solid():
            return
        yield (Direction.NORTH, self.north)
        yield (Direction.EAST, self.east)
        yield (Direction.SOUTH, self.south)
        yield (Direction.WEST, self.west)

    @override
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Cell):
            return NotImplemented
        if self.is_solid() == other.is_solid():
            return True
        return (
            self.north == other.north
            and self.east == other.east
            and self.south == other.south
            and self.west == other.west
        )

    @override
    def __str__(self) -> str:
        if self.is_solid():
            return "####"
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
