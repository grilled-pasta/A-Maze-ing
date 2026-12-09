from enum import Enum
from random import Random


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
    def from_vector(cls, vec: Vector2) -> Direction:
        if vec == Vector2(0, -1):
            return Direction.NORTH
        elif vec == Vector2(0, 1):
            return Direction.SOUTH
        elif vec == Vector2(1, 0):
            return Direction.EAST
        elif vec == Vector2(-1, 0):
            return Direction.WEST
        raise Exception("Invalid vector direction")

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


# This is here to avoid cyclical depenedencies
# Do not move :)
from vector2 import Vector2
