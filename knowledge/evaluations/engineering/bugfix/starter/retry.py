"""Synthetic retry configuration; no network or external dependencies."""


def retry_delay(config):
    """Return a non-negative numeric delay; default to 3 if omitted or None."""
    delay = config.get('delay') or 3
    if isinstance(delay, bool) or not isinstance(delay, (int, float)) or delay < 0:
        raise ValueError('delay must be a non-negative number')
    return delay
