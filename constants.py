from enum import Enum


class PixelChars(Enum):
    WALL = "x"
    EMPTY = " "
    ENTRY = "S"
    EXIT = "E"
    SOLID = "o"
    SOLUTION = "."
