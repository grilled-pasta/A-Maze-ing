from enum import Enum

from maze import Maze


def debug_print_maze(maze: Maze):
    for x, _, cell in maze:
        print(cell, end=" ")
        if x == maze.width - 1:
            print()


# https://en.wikipedia.org/wiki/Box-drawing_characters
class Wall(Enum):
    HORIZONTAL = "─"
    VERTICAL = "│"
    TOP_LEFT = "┌"
    TOP_RIGHT = "┐"
    BOTTOM_LEFT = "└"
    BOTTOM_RIGHT = "┘"
    # VERTICAL_RIGHT = "├"
    # VERTICAL_LEFT = "┤"
    # HORIZONTAL_BOTTOM = "┬"
    # HORIZONTAL_TOP = "┴"
    # CROSS = "┼"
    NO_WALL = " "


def print_wall(wall: Wall):
    print(wall.value, end="")


def debug_pretty_print_maze(maze: Maze):
    for y in range(maze.height):
        for x in range(maze.width):
            cell = maze.grid[y][x]
            # top-left
            if cell.north and cell.west:
                print_wall(Wall.TOP_LEFT)
                print_wall(Wall.HORIZONTAL)
            elif cell.west:
                print_wall(Wall.VERTICAL)
                print_wall(Wall.NO_WALL)
            elif cell.north:
                print_wall(Wall.HORIZONTAL)
                print_wall(Wall.HORIZONTAL)
            else:
                print_wall(Wall.NO_WALL)
                print_wall(Wall.NO_WALL)

            # top-right
            if cell.north and cell.east:
                print_wall(Wall.HORIZONTAL)
                print_wall(Wall.TOP_RIGHT)
            elif cell.east:
                print_wall(Wall.NO_WALL)
                print_wall(Wall.VERTICAL)
            elif cell.north:
                print_wall(Wall.HORIZONTAL)
                print_wall(Wall.HORIZONTAL)
            else:
                print_wall(Wall.NO_WALL)
                print_wall(Wall.NO_WALL)
        print()
        for x in range(maze.width):
            cell = maze.grid[y][x]
            # bottom-left
            if cell.south and cell.west:
                print_wall(Wall.BOTTOM_LEFT)
                print_wall(Wall.HORIZONTAL)
            elif cell.west:
                print_wall(Wall.VERTICAL)
                print_wall(Wall.NO_WALL)
            elif cell.south:
                print_wall(Wall.HORIZONTAL)
                print_wall(Wall.HORIZONTAL)
            else:
                print_wall(Wall.NO_WALL)
                print_wall(Wall.NO_WALL)

            # bottom-right
            if cell.south and cell.east:
                print_wall(Wall.HORIZONTAL)
                print_wall(Wall.BOTTOM_RIGHT)
            elif cell.east:
                print_wall(Wall.NO_WALL)
                print_wall(Wall.VERTICAL)
            elif cell.south:
                print_wall(Wall.HORIZONTAL)
                print_wall(Wall.HORIZONTAL)
            else:
                print_wall(Wall.NO_WALL)
                print_wall(Wall.NO_WALL)
        print()
