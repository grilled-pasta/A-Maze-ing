#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ascii.py                                           :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/05 00:12:21 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/05 02:06:55 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from direction import Direction
from maze import Maze
from vector2 import Vector2


def print_maze(maze: Maze) -> None:
    grid = maze.grid
    for y in range(grid.get_height()):
        if y == 0:
            print("\033[47m", end="")
            print(' ' * (grid.get_width() * 4 + 4), end="")
            print("\033[0m")
        print("\033[47m", end="")
        print(' ' * 2, end="")
        print("\033[0m", end="")
        for pos, cell in grid.column(y):
            print(" " * 4, end="")
        for pos, cell in grid.column(y):
            print(" " * 4, end="")
        print("\033[47m", end="")
        print(' ' * 2, end="")
        print("\033[0m")
        if y == grid.get_height() - 1:
            print("\033[47m", end="")
            print(' ' * (grid.get_width() * 4 + 4), end="")
            print("\033[0m")


def main() -> None:
    maze = Maze.from_pixels_file("maps/squigly.txt")
    maze.solution = [
            Direction.SOUTH,
            Direction.SOUTH,
            Direction.SOUTH,
            Direction.EAST,
            Direction.EAST,
            Direction.EAST,
            Direction.NORTH,
            Direction.NORTH,
            Direction.NORTH,
            Direction.WEST,
            Direction.WEST,
            Direction.SOUTH,
            Direction.SOUTH,
            Direction.EAST,
            Direction.NORTH
    ]
    print_maze(maze)


if __name__ == "__main__":
    main()
