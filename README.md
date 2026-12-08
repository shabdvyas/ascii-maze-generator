# ASCII Maze Generator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Generate a random maze with a depth-first backtracker and print it as ASCII art — with an optional solved path so you can check the way out.

## Features

- Random mazes of any size via --width / --height
- Reproducible mazes with --seed
- Optional --solve mode that marks the solution path with '.'
- Entrance on the left, exit on the right

## How to Run

```bash
python3 ascii_maze_generator.py --help
python3 ascii_maze_generator.py --width 10 --height 6 --seed 42 --solve
```

## Example Output

```
#############
 ..#     # #
##.# ### # #
#..# #   # #
#.### # ### #
#.....#     ..
#############
```

## Author

**Shabd Vyas** — Junior AI Engineer
