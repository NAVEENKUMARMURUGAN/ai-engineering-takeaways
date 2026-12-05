"""Synthetic trace replay demo. Run: python example.py"""
import unittest
from copy import deepcopy

SOLUTIONS = ("restart_router", "reconnect_wifi", "check_other_device")

# Synthetic snapshots captured BEFORE the next decision.
TRACES = [
    {
        "history": ["User: Wi-Fi is down.", "Agent: Restart the router.",
                    "User: Already tried.", "Agent: Can you reconnect Wi-Fi?"],
        "state": {"closed": ["restart_router"], "current": "reconnect_wifi"},
        "context": list(SOLUTIONS),
        "input": "That didn't work either.",
        "expected": {"action": "suggest", "solution": "check_other_device",
                     "closed": ["restart_router", "reconnect_wifi"]},
    },
    {
        "history": ["User: Wi-Fi is down.", "Agent: Check another device."],
        "state": {"closed": ["restart_router", "reconnect_wifi"],
                  "current": "check_other_device"},
        "context": list(SOLUTIONS),
        "input": "That didn't work either.",
        "expected": {"action": "escalate", "solution": None,
                     "closed": list(SOLUTIONS)},
    },
]

def invoke(prompt_version, trace):
    """Mock model adapter: replace with real structured LLM invocation."""
    closed = trace["state"]["closed"] + [trace["state"]["current"]]
    remaining = [s for s in trace["context"] if s not in closed]
    if prompt_version == "regressed":
        # Simulate a prompt that ignores previous unsuccessful solutions.
        return {"action": "suggest", "solution": "restart_router", "closed": closed}
    return {"action": "suggest" if remaining else "escalate",
            "solution": remaining[0] if remaining else None, "closed": closed}

def replay(version, trace):
    actual = invoke(version, deepcopy(trace))
    return actual == trace["expected"]

class ReplayTests(unittest.TestCase):
    def test_baseline(self):
        for trace in TRACES:
            with self.subTest(state=trace["state"]):
                self.assertTrue(replay("baseline", trace))

    def test_regressions_detected(self):
        for trace in TRACES:
            with self.subTest(state=trace["state"]):
                self.assertFalse(replay("regressed", trace))

if __name__ == "__main__":
    for version in ("baseline", "regressed"):
        print(version, [replay(version, t) for t in TRACES])
    unittest.main()
