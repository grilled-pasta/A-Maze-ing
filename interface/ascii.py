#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ascii.py                                           :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/05 00:12:21 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/05 05:05:19 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from direction import Direction
from grid import Grid
from maze import Maze
from vector2 import Vector2
from cell import Cell

import time
from sys import stdout
from collections.abc import Generator


BLACK = '\033[30m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
WHITE = '\033[37m'
BLACK_BG = '\033[40m'
RED_BG = '\033[41m'
GREEN_BG = '\033[42m'
YELLOW_BG = '\033[43m'
BLUE_BG = '\033[44m'
MAGENTA_BG = '\033[45m'
CYAN_BG = '\033[46m'
WHITE_BG = '\033[47m'
RESET = '\033[0m'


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


# def render_cell(position: Vector2, cell: Cell, grid: Grid) -> Generator[str]:
#     x, y = position.x, position.y
#     # north_n = grid.neighbor(position, Vector2(y - 1, x))
#     # east_n = grid.neighbor(position, Vector2(y, x + 1))
#     south_n = grid.neighbor(position, Vector2(y + 1, x))
#     west_n = grid.neighbor(position, Vector2(y, x - 1))
#     if cell.north:
#         yield f"{BLACK_BG}   {RESET}"
#     else:
#         yield f"{WHITE_BG}   {RESET}"
#     if cell.west:
#         yield f"{BLACK_BG} x {RESET}"
#     else:
#         yield f"{WHITE_BG}   {RESET}"
#     if south_n is None and cell.south:
#         yield f"{BLACK_BG}   {RESET}"
#     if west_n is None and cell.west:
#         yield f"{BLACK_BG}   {RESET}"
#
#
# def move_cursor(x: int, y: int) -> None:
#     res = f"\033[{y + 1};{x + 1}H"
#     _ = stdout.write(res)
#
#
# def draw_cell(position: Vector2, cell: Cell, grid: Grid) -> None:
#     move_cursor(position.y * 3, position.x * 3)
#
#     for line in render_cell(position, cell, grid):
#         _ = stdout.write(line)
#         move_cursor(position.y * 3, position.x * 3 + 1)


def print_maze(maze: Maze, solution_vectors: list[Vector2]) -> None:
    _ = stdout.write("\033[3J\033[2J\033[H")
    grid = maze.grid
    for _ in range(grid.get_width() * 4 + 6):
        _ = stdout.write(f"{WHITE_BG} {RESET}")
    _ = stdout.write("\n")
    for y in range(grid.get_height()):
        _ = stdout.write(f"{WHITE_BG}  {RESET}")
        for x in range(grid.get_width()):
            pos = Vector2(x, y)
            cell = grid.get_cell(pos)
            _ = stdout.write(f"{BLACK_BG}  {RESET}")
            if cell.north:
                _ = stdout.write(f"{BLACK_BG}  {RESET}")
            else:
                _ = stdout.write(f"{WHITE_BG}  {RESET}")
            if x == grid.get_width() - 1:
                pos = Vector2(x, y)
                cell = grid.get_cell(pos)
                if cell.east:
                    _ = stdout.write(f"{BLACK_BG}  {RESET}")
                else:
                    _ = stdout.write(f"{WHITE_BG}  {RESET}")
        _ = stdout.write(f"{WHITE_BG}  {RESET}")
        _ = stdout.write("\n")
        _ = stdout.write(f"{WHITE_BG}  {RESET}")
        for x in range(grid.get_width()):
            pos = Vector2(x, y)
            cell = grid.get_cell(pos)
            if cell.west:
                _ = stdout.write(f"{BLACK_BG}  {RESET}")
            else:
                _ = stdout.write(f"{WHITE_BG}  {RESET}")
            if pos in [maze.entry, maze.exit]:
                _ = stdout.write(f"{CYAN_BG}  {RESET}")
            elif pos in solution_vectors:
                _ = stdout.write(f"{MAGENTA_BG}  {RESET}")
            else:
                _ = stdout.write(f"{WHITE_BG}  {RESET}")
            if x == grid.get_width() - 1:
                pos = Vector2(x, y)
                cell = grid.get_cell(pos)
                if cell.east:
                    _ = stdout.write(f"{BLACK_BG}  {RESET}")
                else:
                    _ = stdout.write(f"{WHITE_BG}  {RESET}")
        _ = stdout.write(f"{WHITE_BG}  {RESET}")
        _ = stdout.write("\n")
        if y == grid.get_height() - 1:
            _ = stdout.write(f"{WHITE_BG}  {RESET}")
            for x in range(grid.get_width()):
                pos = Vector2(x, y)
                cell = grid.get_cell(pos)
                if cell.south:
                    _ = stdout.write(f"{BLACK_BG}    {RESET}")
                else:
                    # if pos + Vector2(0, 1) in solution_vectors:
                    #     _ = stdout.write(f"{WHITE_BG}  {RESET}")
                    # else:
                    _ = stdout.write(f"{WHITE_BG}    {RESET}")
                if x == grid.get_width() - 1:
                    pos = Vector2(x, y)
                    cell = grid.get_cell(pos)
                    if cell.east:
                        _ = stdout.write(f"{BLACK_BG}  {RESET}")
                    else:
                        _ = stdout.write(f"{WHITE_BG}  {RESET}")
            _ = stdout.write(f"{WHITE_BG}  {RESET}")
            _ = stdout.write("\n")
    for _ in range(grid.get_width() * 4 + 6):
        _ = stdout.write(f"{WHITE_BG} {RESET}")
    _ = stdout.write("\n")
    _ = stdout.flush()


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
    solution_vectors = solution_to_vector(maze)
    for i in range(len(solution_vectors)):
        print_maze(maze, solution_vectors[:i])
    # print_maze(maze, solution_vectors)
        time.sleep(0.1)


if __name__ == "__main__":
    main()
