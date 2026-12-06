from pathlib import Path
from collections import Counter


class Sequence:
    def __init__(self) -> None:
        self.sequence = "roygbv"
        self.position = "r"

    def __str__(self) -> str:
        return f"Current position: {self.position}"

    def distance(self, start: str, end: str) -> int:
        """Get distance of two points."""
        start = self.sequence.index(self.position)
        end = self.sequence.index(end)
        distance = (end - start) % len(self.sequence)
        if distance == 0:
            distance = len(self.sequence)
        
        return distance

    def go(self, where: str) -> int:
        """Move to a waypoint and return the distance."""
        distance = self.distance(self.position, where)
        self.position = where
        return distance

    def travel(self, waypoints: str) -> int:
        """Travel through waypoints and return total distance."""
        distance = 0

        for step in waypoints.strip():
            distance += self.go(step)

        return distance

    def max_dist(self, current: str, nodes: list) -> str:
        """Get max dist node."""
        max_dst = -1
        result_node = ""
        for node in nodes:
            distance = self.distance(current, node)
            if  distance > max_dst:
                result_node = node
                max_dst = distance
        return result_node

    def newpath_distance(self, input: str) -> str:
        """Get new max path."""
        counter = dict(Counter(input))
        current = "r"
        result_path = ""
        nodes = list(counter.keys())
        for _ in range(len(nodes)):
            target = self.max_dist(current, nodes)
            result_path += target * counter.get(target)
            nodes.remove(target)
            current = target
        return self.travel(result_path)




day2_root = Path("day2")
test_input = (day2_root / "test_input.txt").read_text(encoding="utf-8")
real_input = (day2_root / "input.txt").read_text(encoding="utf-8")

print(f"PART 1 Test case: {Sequence().travel(test_input)}")
print(f"PART 1: {Sequence().travel(real_input)}")

print(f"PART 2: {Sequence().newpath_distance(real_input)}")