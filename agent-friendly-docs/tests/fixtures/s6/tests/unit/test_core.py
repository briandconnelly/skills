"""Unit tests for the counting logic."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from tally.core import count_events


class CountEventsTest(unittest.TestCase):
    def test_counts_per_customer(self) -> None:
        events = [{"customer": "a"}, {"customer": "b"}, {"customer": "a"}]
        assert count_events(events) == {"a": 2, "b": 1}

    def test_empty(self) -> None:
        assert count_events([]) == {}


if __name__ == "__main__":
    unittest.main()
