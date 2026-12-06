# day1
from pathlib import Path
from collections import Counter

def get_input_list(src: Path) -> list[int]:
    """Get parsed input"""
    content = src.read_text(encoding="utf-8")
    return [int(value.strip()) for value in content.split("\n")]

def most_common(vals: list) -> list:
    """return most common list."""
    counter = Counter(vals)
    return counter.most_common()

day1_root = Path("day1")
test_input = day1_root / "test_input.txt"
real_input = day1_root / "input.txt"

def part1(most_common: list) -> int:
    """Part 1 solution"""
    return most_common[0][0] * most_common[1][0] * most_common[2][0]

def part2(most_common: list) -> int:
    """Part 2 solution."""
    return most_common[-1][0] * most_common[-2][0] * most_common[-3][0]

test_common = most_common(get_input_list(test_input))
common = most_common(get_input_list(real_input))
print(f"PART 1 test: {part1(test_common)}")
print(f"PART 1 result: {part1(common)}")
print(f"PART 2 test: {part2(test_common)}")
print(f"PART 2 result: {part2(common)}")