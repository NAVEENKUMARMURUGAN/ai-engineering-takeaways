"""Offline demonstration of exact shared prefixes; not a real KV-cache benchmark."""
import json
import unittest


def assemble(timestamp: str, query: str, *, stable_first: bool) -> str:
    static = json.dumps(
        {"instructions": "Diagnose pipeline failures using evidence.",
         "tools": ["read_logs", "check_status"]},
        sort_keys=True,
        separators=(",", ":"),
    )
    dynamic = json.dumps({"timestamp": timestamp, "query": query}, sort_keys=True)
    # Timestamp first in the dynamic block, for a deliberately poor layout.
    dynamic = f"time={timestamp}\n{dynamic}"
    return "\n".join((static, dynamic) if stable_first else (dynamic, static))


def shared_prefix_chars(a: str, b: str) -> int:
    for index, (left, right) in enumerate(zip(a, b)):
        if left != right:
            return index
    return min(len(a), len(b))


class AssemblyTests(unittest.TestCase):
    def test_stable_prefix(self):
        a = assemble("01", "failure A", stable_first=True)
        b = assemble("02", "failure B", stable_first=True)
        self.assertGreater(shared_prefix_chars(a, b), 50)

    def test_dynamic_prefix(self):
        a = assemble("01", "failure A", stable_first=False)
        b = assemble("02", "failure B", stable_first=False)
        self.assertLess(shared_prefix_chars(a, b), 10)


if __name__ == "__main__":
    for stable in (False, True):
        a = assemble("01", "failure A", stable_first=stable)
        b = assemble("02", "failure B", stable_first=stable)
        print(f"stable_first={stable}: shared characters={shared_prefix_chars(a, b)}")
    unittest.main()
