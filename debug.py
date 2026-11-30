from maze import Maze


def debug_print_maze(maze: Maze):
    """Very temporary function to debug walls"""
    for x, _, cell in maze:
        print(cell, end=" ")
        if x == maze.width - 1:
            print()
