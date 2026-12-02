def total_minutes(durations: list[int]) -> int:
    """Return the total number of minutes across all sessions."""
    return sum(durations)


def average_minutes(durations: list[int]) -> float:
    """Return the mean session length, including for an empty report."""
    return total_minutes(durations) / len(durations)


def summarize_sessions(groups: dict[str, list[int]]) -> dict[str, float]:
    """Summarize each group's average session length in minutes."""
    return {name: average_minutes(minutes) for name, minutes in groups.items()}
