"""Datetime utilities — Unix epoch timestamp helpers and ISO format conversion."""

import time
from datetime import datetime, timezone


def current_epoch_timestamp() -> int:
    """Return the current UTC time as an integer Unix epoch timestamp (seconds)."""
    return int(time.time())


def epoch_to_iso(epoch_ts: int | float | str | None) -> str | None:
    """Convert a Unix epoch timestamp (seconds) to an ISO-8601 string.

    If epoch_ts is already an ISO string or invalid, return as string.
    """
    if epoch_ts is None:
        return None
    if isinstance(epoch_ts, str):
        # If it's already an ISO string or digits as string
        if epoch_ts.isdigit():
            epoch_ts = int(epoch_ts)
        else:
            return epoch_ts
    try:
        dt = datetime.fromtimestamp(float(epoch_ts), tz=timezone.utc)
        return dt.isoformat()
    except (ValueError, OSError, OverflowError):
        return str(epoch_ts)
