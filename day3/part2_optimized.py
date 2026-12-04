import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="AOC 2026 Day 3 Part 2 (optimized)")
parser.add_argument(
    "input_file",
    nargs="?",
    default="test_input.txt",
    help="input file to read (default: test_input.txt)",
)
args = parser.parse_args()

print("AOC 2026 Day 3 Part 2 (optimized)")

# Use the path as given if it exists, otherwise look next to this script.
input_path = Path(args.input_file)
if not input_path.exists():
    input_path = Path(__file__).parent / args.input_file

lines: list[str] = []

with open(input_path) as f:
    for line in f:
        lines.append(line.rstrip("\n"))

# (row, column) of every tree. Anything off the grid is simply not in the set,
# so membership checks double as bounds checks.
trees = {
    (y, x)
    for y, line in enumerate(lines)
    for x, c in enumerate(line)
    if c == "#"
}

result = 0

# Treat each pair of trees (a, b) as one side of a square. Walking a square
# clockwise, exactly one of its four sides steps right and not up
# (dx >= 1, dy >= 0), so only accepting those pairs counts each square once.
for ay, ax in trees:
    for by, bx in trees:
        dx, dy = bx - ax, by - ay
        if dx < 1 or dy < 0:
            continue
        # Turn the side 90 degrees clockwise (y points down) to get the
        # other two corners.
        if (by + dx, bx - dy) in trees and (ay + dx, ax - dy) in trees:
            result += 1

print("Result:", result)
