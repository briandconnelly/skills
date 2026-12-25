"""Integration test: counting a day of events end to end."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from tally.core import count_events


class DailyFlowTest(unittest.TestCase):
    def test_day_of_events(self) -> None:
        events = [{"customer": f"c{i % 3}"} for i in range(9)]
        assert count_events(events) == {"c0": 3, "c1": 3, "c2": 3}


if __name__ == "__main__":
    unittest.main()
