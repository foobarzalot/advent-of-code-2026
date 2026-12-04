import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="AOC 2026 Day 3 Part 2")
parser.add_argument(
    "input_file",
    nargs="?",
    default="test_input.txt",
    help="input file to read (default: test_input.txt)",
)
args = parser.parse_args()

print("AOC 2026 Day 3 Part 2")

# Use the path as given if it exists, otherwise look next to this script.
input_path = Path(args.input_file)
if not input_path.exists():
    input_path = Path(__file__).parent / args.input_file

lines: list[str] = []

with open(input_path) as f:
    for line in f:
        lines.append(line.rstrip("\n"))

def count_squares_at(lines: list[str], row: int, left: int) -> int:
    """Count squares, at any rotation, that have a corner at (row, left).

    Each side of a square is an (x_offset, y_offset) step, with y pointing
    down. Walking the square clockwise, exactly one of its four sides has
    x_offset >= 1 and y_offset >= 0, so only trying those steps from each
    corner counts every square exactly once.
    """
    height = len(lines)
    width = len(lines[row])

    def is_tree(y: int, x: int) -> bool:
        # Check both ends: a negative index would silently wrap around.
        return 0 <= y < height and 0 <= x < len(lines[y]) and lines[y][x] == "#"

    count = 0
    # Manhattan distance of one side: x_offset + y_offset.
    for distance in range(1, width + height):
        for x_offset in range(distance, 0, -1):
            y_offset = distance - x_offset
            # Base case is (distance, 0): the next axis-aligned point to the right.
            step_x, step_y = x_offset, y_offset
            y, x = row, left
            found = True
            # Find the other three corners, turning 90 degrees clockwise each time.
            for _ in range(3):
                y, x = y + step_y, x + step_x
                if not is_tree(y, x):
                    found = False
                    break
                step_x, step_y = -step_y, step_x  # rotate clockwise
            if found:
                count += 1
    return count


result = 0

# for line in lines:
#     print(line)

for row in range(len(lines)):
    line = lines[row]
    for left in range(len(line)):
        if line[left] == "#":
            result += count_squares_at(lines, row, left)

print("Result:", result)
