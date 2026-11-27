_This project has been created as part of the 42 curriculum by alkonsta,
rvolovoy._

# Description

# Instructions

# Resources

## venv

Create env with:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

After installing new dependency run:

```sh
pip freeze > requirements.txt
```

## Coordinates

`y` is `height`, `x` is `width`.

Iterate over the maze like so:

```py
for y in range(maze.height):
    for x in range(maze.width):
        cell = maze.grid[y][x]

```

Or use an iterator:

```py
for x, y, cell in maze:
    pass
```

# algos

- [Fun generator](https://www.asciiart.eu/ascii-maze-generator)
- Origin Shift: simple and makes perfect maze.
  [Youtube](https://www.youtube.com/watch?v=zbXKcDVV4G0)

# TODO

- [ ] Makefile
- [ ] Virtual env (venv)
- [ ] Creating a `.whl` package
- [ ] LICENSE.md
- [ ] Testing :)
- [ ] Base data structures

## Alla

- [ ] Maze rendering
- [ ] Maze rendering animation
- [ ] UI rendering and integration

## Roman

- [ ] Maze generation/validation
- [ ] Two maze generation algos
- [ ] Configuration loading/saving/validation
- [ ] Output saving
