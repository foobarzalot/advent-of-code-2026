import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="AOC 2026 Day 3 Part 1")
parser.add_argument(
    "input_file",
    nargs="?",
    default="test_input.txt",
    help="input file to read (default: test_input.txt)",
)
args = parser.parse_args()

print("AOC 2026 Day 3 Part 1")

# Use the path as given if it exists, otherwise look next to this script.
input_path = Path(args.input_file)
if not input_path.exists():
    input_path = Path(__file__).parent / args.input_file

lines: list[str] = []

with open(input_path) as f:
    for line in f:
        lines.append(line.rstrip("\n"))

result = 0

# for line in lines:
#     print(line)

for row in range(len(lines)):
    line = lines[row]
    for left in range(len(line)):
        if line[left] != "#":
            continue
        # Top-left corner found; look for a top-right corner on the same row.
        for right in range(left + 1, len(line)):
            if line[right] != "#":
                continue
            # The square's side length is the distance between the top corners,
            # so the bottom corners are that many rows further down.
            bottom = row + (right - left)
            if bottom >= len(lines):
                continue
            if lines[bottom][left] == "#" and lines[bottom][right] == "#":
                result += 1

print("Result:", result)
