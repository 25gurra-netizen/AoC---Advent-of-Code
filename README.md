# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com), written in Python.

## Layout

```
aoc/
├── aoc_helper/        # shared helper (input loading/downloading)
├── template/          # solution.py copied for each new day
├── 2024/
├── 2025/
│   └── day01/
│       ├── solution.py
│       ├── example.txt    # example input from the puzzle text
│       └── input.txt      # personal puzzle input (gitignored)
├── new_day.sh         # scaffolds a new day from the template
└── pyproject.toml
```

## Setup

```sh
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

The editable install makes `aoc_helper` importable from every solution.

### Session cookie (for auto-downloading inputs)

1. Log in to adventofcode.com in your browser.
2. Copy the value of the `session` cookie from the dev tools.
3. Save it either way:
   - `export AOC_SESSION=<value>`, or
   - put it in a file named `.aoc_session` in the repo root (gitignored).

## Usage

Start a new day (defaults to today, or pass year and day):

```sh
./new_day.sh              # today
./new_day.sh 2025 3       # 2025 day 3
```

Paste the puzzle's example into `example.txt`, then run:

```sh
python 2025/day03/solution.py --example   # run on the example
python 2025/day03/solution.py             # run on your real input (downloaded on first run)
```

## Notes

- Puzzle inputs are gitignored, as Advent of Code asks that they are not shared publicly.
- Never commit your session cookie.
