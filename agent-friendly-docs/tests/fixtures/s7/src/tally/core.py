"""Core counting logic."""

from collections import Counter


def count_events(events: list[dict]) -> dict[str, int]:
    """Return the number of events per customer id."""
    return dict(Counter(event["customer"] for event in events))
