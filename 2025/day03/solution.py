import sys
from pathlib import Path

from aoc_helper import get_input, read_example

HERE = Path(__file__).resolve().parent
YEAR = int(HERE.parent.name)
DAY = int(HERE.name.removeprefix("day"))


def parse(data: str):
    return data.strip().splitlines()


def part1(data) -> int:
    return 0


def part2(data) -> int:
    return 0


if __name__ == "__main__":
    use_example = "--example" in sys.argv
    raw = read_example(YEAR, DAY) if use_example else get_input(YEAR, DAY)
    data = parse(raw)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
