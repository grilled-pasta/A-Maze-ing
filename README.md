_This project has been created as part of the 42 curriculum by alkonsta,
rvolovoy._

# Description

# Instructions

# Resources

## venv -> uv

Python Version **3.14.1**

```bash
# Install with pip
pip install uv

# Install as standalone
curl -LsSf https://astral.sh/uv/install.sh | sh

# Run a program
uv run file.py

# Install a package
uv add package-name
```

## Coordinates

`y` is `height`, `x` is `width`.

Iterate over the maze like so:

```py
for pos, cell in maze.grid:
    pass
```

# algos

- [Fun generator](https://www.asciiart.eu/ascii-maze-generator)
- Origin Shift: simple and makes perfect maze.
  [Youtube](https://www.youtube.com/watch?v=zbXKcDVV4G0)

# TODO

- [ ] Makefile
- [x] Virtual env (venv)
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
