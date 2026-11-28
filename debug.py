from maze import Maze


def debug_print_maze(maze: Maze):
    for x, _, cell in maze:
        print(cell, end=" ")
        if x == maze.width - 1:
            print()


def print_wall(present: bool):
    print("x" if present else " ", end="")


def debug_pretty_print_maze(maze: Maze):
    for y in range(maze.height):
        for x in range(maze.width):
            cell = maze.grid[y][x]
            # top row
            print_wall(cell.west or cell.north)
            print_wall(cell.north)
            print_wall(cell.east or cell.north)
        print()
        for x in range(maze.width):
            cell = maze.grid[y][x]
            # top row
            print_wall(cell.west)
            print_wall(False)
            print_wall(cell.east)
        print()
        for x in range(maze.width):
            cell = maze.grid[y][x]
            # top row
            print_wall(cell.west or cell.south)
            print_wall(cell.south)
            print_wall(cell.east or cell.south)
        print()
