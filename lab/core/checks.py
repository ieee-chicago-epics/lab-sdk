"""Shared input checks (argument types, number ranges).

Each check raises a friendly error if the value is wrong, and does nothing
if it is fine.
"""

import math

from lab.core.errors import InputError


def check_whole_number(name, value):
    """Check that value is a whole number, like 3."""
    # In Python, True and False count as 1 and 0, so rule them out first.
    if isinstance(value, bool) or not isinstance(value, int):
        raise InputError(f"{name} must be a whole number, like 1 (you gave {value!r}).")


def check_number(name, value):
    """Check that value is a normal number, like 45 or 2.5."""
    is_number = isinstance(value, (int, float)) and not isinstance(value, bool)
    if not is_number or (isinstance(value, float) and not math.isfinite(value)):
        raise InputError(f"{name} must be a number, like 45 or 2.5 (you gave {value!r}).")


def check_range(name, value, lowest, highest):
    """Check that value is between lowest and highest (both allowed)."""
    if not lowest <= value <= highest:
        raise InputError(
            f"{name} must be between {lowest} and {highest} (you gave {value!r})."
        )
