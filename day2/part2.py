import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="AOC 2026 Day 2 Part 2")
parser.add_argument(
    "input_file",
    nargs="?",
    default="test_input.txt",
    help="input file to read (default: test_input.txt)",
)
args = parser.parse_args()

print("AOC 2026 Day 2 Part 2")

# Use the path as given if it exists, otherwise look next to this script.
input_path = Path(args.input_file)
if not input_path.exists():
    input_path = Path(__file__).parent / args.input_file

# The waypoint colors in the order they repeat.
ORDER = "roygbv"

# Letter -> position in ORDER, e.g. "r" -> 0, "v" -> 5.
INDEX = {letter: i for i, letter in enumerate(ORDER)}

# The order to sort each program's letters into before running it.
SORT_ORDER = "rvbgyo"
SORT_INDEX = {letter: i for i, letter in enumerate(SORT_ORDER)}


def waypoint_distance(previous: str, destination: str) -> int:
    """Distance from the previous waypoint to the next destination waypoint."""
    start = INDEX[previous]
    end = INDEX[destination]
    if end > start:
        return end - start
    if start > end:
        return len(ORDER) + end - start
    return len(ORDER)


total = 0
previous = "r"  # the robot starts at a red waypoint

with open(input_path) as f:
    for line in f:
        line = line.rstrip("\n")
        line = "".join(sorted(line, key=lambda letter: SORT_INDEX[letter]))
        print(line)
        for destination in line:
            total += waypoint_distance(previous, destination)
            previous = destination

print("Total distance:", total)
