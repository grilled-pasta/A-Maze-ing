#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    renderer.py                                        :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/03 20:19:51 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/05 02:40:31 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from direction import Direction
from maze import Maze
from vector2 import Vector2
import time

RESET: str = "\x1b[0m"
BG_RED: str = "\x1b[41m"
RED: str = "\x1b[31m"


def solution_to_vector(maze: Maze) -> list[Vector2]:
    res: list[Vector2] = []
    res.append(maze.entry)
    prev = maze.entry
    for direction in maze.solution:
        match direction:
            case Direction.NORTH:
                temp = Vector2(prev.x, prev.y - 1)
            case Direction.EAST:
                temp = Vector2(prev.x + 1, prev.y)
            case Direction.SOUTH:
                temp = Vector2(prev.x, prev.y + 1)
            case Direction.WEST:
                temp = Vector2(prev.x - 1, prev.y)
        res.append(temp)
        prev = temp
    return res


def print_maze(maze: Maze) -> None:
    grid = maze.grid
    solution_vectors = solution_to_vector(maze)
    for y in range(grid.get_height()):
        for x in range(grid.get_width()):
            cell = grid.get_cell(Vector2(x, y))
            print("*", end="")
            print("---" if cell.north else "   ", end="")
            if x == grid.get_width() - 1:
                print("*", end="")
        print()
        for x in range(grid.get_width()):
            cell = grid.get_cell(Vector2(x, y))
            print("|" if cell.west else " ", end="")
            print(" ", end="")
            pos = Vector2(x, y)
            if pos in [maze.entry, maze.exit]:
                print("S" if pos == maze.entry
                      else "E", end="")
            elif pos in solution_vectors:
                print("+", end="")
            else:
                print(" ", end="")
            print(" ", end="")
            if x == grid.get_width() - 1:
                print("|" if cell.east else "  ", end="")
        if y == grid.get_height() - 1:
            print()
            for x in range(grid.get_width()):
                cell = grid.get_cell(Vector2(x, y))
                print("*", end="")
                print("---" if cell.south else "   ", end="")
                if x == grid.get_width() - 1:
                    print("*", end="")
        print()


def maze_str_gen(maze: Maze) -> str:
    res: str = ""
    grid = maze.grid
    solution_vectors = solution_to_vector(maze)
    for y in range(grid.get_height()):
        for x in range(grid.get_width()):
            cell = grid.get_cell(Vector2(x, y))
            res += "*"
            res += "---" if cell.north else "   "
            if x == grid.get_width() - 1:
                res += "*"
        res += '\n'
        for x in range(grid.get_width()):
            cell = grid.get_cell(Vector2(x, y))
            res += "|" if cell.west else " "
            res += " "
            pos = Vector2(x, y)
            if pos in solution_vectors:
                if pos in [maze.entry, maze.exit]:
                    res += "S" if pos == maze.entry else "E"
                else:
                    res += "+"
            else:
                res += " "
            res += " "
            if x == grid.get_width() - 1:
                res += "|" if cell.east else "  "
        if y == grid.get_height() - 1:
            res += '\n'
            for x in range(grid.get_width()):
                cell = grid.get_cell(Vector2(x, y))
                res += "*"
                res += "---" if cell.south else "   "
                if x == grid.get_width() - 1:
                    res += "*"
        res += "\n"
    return res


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
    # print_maze(maze)
    print(maze_str_gen(maze), end="")


if __name__ == "__main__":
    main()
