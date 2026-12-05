_This project has been created as part of the 42 curriculum by alkonsta,
rvolovoy._

# Description

# Instructions

# Resources

## venv -> uv
Python Version __3.14.1__
```bash
pip install uv

uv init --bare

uv python pin 3.14.1

uv add -r requirements.txt

uv sync

# usage
uv run python file.py
uv add package-name
```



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
for pos, cell in maze.grid:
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
