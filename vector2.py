class Vector2:
    """Vector that represents positions or directions on the grid.
    x value grows left to right.
    y value grows top to bottom!
    """

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    @classmethod
    def zero(cls) -> Vector2:
        return cls(0, 0)

    @classmethod
    def from_tuple(cls, t: tuple[int, int]) -> Vector2:
        return cls(t[0], t[1])

    def copy(self) -> Vector2:
        return Vector2(self.x, self.y)

    def __str__(self) -> str:
        return f"Vector2(x={self.x}, y={self.y})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __lt__(self, other: Vector2) -> bool:
        return self.x < other.x and self.y < other.y

    def __le__(self, other: Vector2) -> bool:
        return self.x <= other.x and self.y <= other.y

    def __gt__(self, other: Vector2) -> bool:
        return self.x > other.x and self.y > other.y

    def __ge__(self, other: Vector2) -> bool:
        return self.x >= other.x and self.y >= other.y

    def __add__(self, other: Vector2 | Direction) -> Vector2:
        if type(other) is Vector2:
            return Vector2(self.x + other.x, self.y + other.y)
        if type(other) is Direction:
            other = other.as_vector()
            return Vector2(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __sub__(self, other: Vector2 | Direction) -> Vector2:
        if type(other) is Vector2:
            return Vector2(self.x - other.x, self.y - other.y)
        if type(other) is Direction:
            other = other.as_vector()
            return Vector2(self.x - other.x, self.y - other.y)
        return NotImplemented

    def __neg__(self) -> Vector2:
        return Vector2(-self.x, -self.y)

    def __hash__(self) -> int:
        return hash((self.x, self.y))


# This is here to avoid cyclical depenedencies
# Do not move :)
from direction import Direction
