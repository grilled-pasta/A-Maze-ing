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
