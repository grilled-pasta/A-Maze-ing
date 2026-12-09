from enum import Enum
from random import Random
from typing import Self

from vector2 import Vector2


class Direction(Enum):
    NORTH = Vector2(0, -1)
    EAST = Vector2(1, 0)
    SOUTH = Vector2(0, 1)
    WEST = Vector2(-1, 0)

    @classmethod
    def random(cls, random: Random) -> Direction:
        v = random.randint(0, 3)
        match v:
            case 0:
                return Direction.NORTH
            case 1:
                return Direction.SOUTH
            case 2:
                return Direction.EAST
            case _:
                return Direction.WEST

    @classmethod
    def __from_idx(cls, idx: int) -> Direction:
        idx = idx % 4
        match idx:
            case 0:
                return Direction.NORTH
            case 1:
                return Direction.EAST
            case 2:
                return Direction.SOUTH
            case _:
                return Direction.WEST

    def __get_idx(self) -> int:
        match self:
            case Direction.NORTH:
                return 0
            case Direction.EAST:
                return 1
            case Direction.SOUTH:
                return 2
            case Direction.WEST:
                return 3

    def rotate(self, amount: int) -> Direction:
        """Returns new direction rotated by amount quarter turns.
        Positive is CW, negative is CCW"""
        return self.__from_idx(self.__get_idx() + amount)

    def __neg__(self) -> Direction:
        return self.rotate(2)

    def __str__(self) -> str:
        return self.name.lower()

    def __repr__(self) -> str:

        return str(self)
