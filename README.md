# 479 Bytes: Padded-Grid BFS Shortest Path Across T ASCII Mazes

[![Bounty](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/banggipalok-coder/tiny-maze-v3/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/banggipalok-coder/tiny-maze-v3/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Each maze is flattened into one padded string (wall rows on top and bottom, a `#` separator between rows), so the four neighbours of any cell are just index offsets `+1, -1, +W, -W` with no bounds checks. A set-frontier BFS expands one distance layer at a time until the exit cell appears or the frontier empties, printing the layer count or `-1`.

Run with `python3 main.py`: it reads `*.in` files from `$MAKEFUN_INPUT_DIR` (default `/input`) and writes matching `.out` files to `$MAKEFUN_OUTPUT_DIR` (default `/output`), or reads stdin and writes stdout when no input files are present.
