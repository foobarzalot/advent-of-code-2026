from pathlib import Path

print("AOC 2026 Day 1 Part 1")

input_path = Path(__file__).parent / "test_input.txt"

with open(input_path) as f:
    for line in f:
        print(line.rstrip("\n"))
