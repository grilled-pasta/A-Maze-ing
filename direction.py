from enum import Enum
from random import Random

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

    def __neg__(self) -> Direction:
        if self == Direction.NORTH:
            return Direction.SOUTH
        elif self == Direction.SOUTH:
            return Direction.NORTH
        if self == Direction.EAST:
            return Direction.WEST
        return Direction.EAST

    def __str__(self) -> str:
        return self.name.lower()

    def __repr__(self) -> str:

        return str(self)
