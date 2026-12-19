"""Shared structural checks for clerk reply envelopes."""

from collections.abc import Mapping


ENVELOPE_KEYS = frozenset({"status", "outcome", "ids", "items", "readback", "error"})
ENVELOPE_STATUSES = frozenset({"ok", "refused", "error", "unavailable"})
ERROR_KEYS = frozenset({"code", "message"})


def is_clerk_envelope(value):
    """Return whether value has the shared clerk envelope structure."""
    if not isinstance(value, Mapping) or set(value) != ENVELOPE_KEYS:
        return False

    status = value.get("status")
    if not isinstance(status, str) or status not in ENVELOPE_STATUSES:
        return False

    error = value.get("error")
    if error is None:
        return True
    return (
        isinstance(error, Mapping)
        and set(error) == ERROR_KEYS
        and isinstance(error.get("code"), str)
        and isinstance(error.get("message"), str)
    )
