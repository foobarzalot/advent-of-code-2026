import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="AOC 2026 Day 1 Part 1")
parser.add_argument(
    "input_file",
    nargs="?",
    default="test_input.txt",
    help="input file to read (default: test_input.txt)",
)
args = parser.parse_args()

print("AOC 2026 Day 1 Part 1")

# Use the path as given if it exists, otherwise look next to this script.
input_path = Path(args.input_file)
if not input_path.exists():
    input_path = Path(__file__).parent / args.input_file

counts: dict[int, int] = {}

with open(input_path) as f:
    for line in f:
        # print(line.rstrip("\n"))
        value = int(line)
        counts[value] = counts.get(value, 0) + 1

pairs: list[tuple[int, int]] = []

for key, count in counts.items():
    # print(key, count)
    pairs.append((key, count))

pairs.sort(key=lambda pair: pair[1], reverse=True)

# print("Sorted by count:")
# for key, count in pairs:
    # print(key, count)

product = 1
for key, count in pairs[:3]:
    product *= key

print("Product of top three keys:", product)
