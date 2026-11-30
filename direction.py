import random
from enum import Enum

from vector2 import Vector2


class Direction(Enum):
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8

    def as_vector(self) -> Vector2:
        if self == Direction.NORTH:
            return Vector2(0, -1)
        elif self == Direction.SOUTH:
            return Vector2(0, 1)
        elif self == Direction.EAST:
            return Vector2(1, 0)
        return Vector2(-1, 0)

    @classmethod
    def random(cls) -> "Direction":
        r = random.randint(0, 3)
        if r == 0:
            return Direction.NORTH
        elif r == 1:
            return Direction.EAST
        elif r == 2:
            return Direction.SOUTH
        return Direction.WEST
