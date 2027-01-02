"""Friendly errors for the lab SDK.

Students should see a short, clear message, not a long stack trace.
Every error the SDK raises on purpose inherits from LabError. When a
LabError is not caught, only its message is printed.
"""

import sys

__all__ = [
    "LabError",
    "InputError",
    "JointError",
    "AngleError",
    "ModeError",
    "install_friendly_errors",
]


def _show(value):
    """Turn a value into plain text: 120.0 -> 120, 'a' -> 'a' (in quotes)."""
    if isinstance(value, bool):
        return repr(value)
    if isinstance(value, (int, float)):
        if isinstance(value, float) and value.is_integer():
            value = int(value)
        return str(value)
    return repr(value)


class LabError(Exception):
    """Base class for every error the lab SDK raises on purpose."""

    def __init__(self, message):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return self.message


class InputError(LabError):
    """A value has the wrong type, or is too small or too big."""


class JointError(LabError):
    """The joint number does not exist."""

    def __init__(self, joint, lowest, highest):
        self.joint = joint
        message = (
            f"There is no joint {_show(joint)}. "
            f"Joints are numbered from {_show(lowest)} to {_show(highest)}."
        )
        super().__init__(message)


class AngleError(LabError):
    """The angle is outside what the joint can do."""

    def __init__(self, joint, angle, lowest, highest):
        self.joint = joint
        self.angle = angle
        message = (
            f"Joint {_show(joint)} can only move between "
            f"{_show(lowest)}° and {_show(highest)}° "
            f"(you asked for {_show(angle)}°)"
        )
        super().__init__(message)


class ModeError(LabError):
    """The SDK mode (mock or ros) is wrong or not available."""


def _print_message(exc):
    """Print just the friendly message (no stack trace)."""
    text = str(exc)
    try:
        print(text, file=sys.stderr)
    except UnicodeEncodeError:
        # Some old consoles cannot show the degree sign.
        print(text.replace("°", " degrees"), file=sys.stderr)


def install_friendly_errors():
    """Hide the stack trace for LabError. Safe to call more than once."""
    if getattr(sys.excepthook, "_is_lab_hook", False):
        return
    previous = sys.excepthook

    def hook(exc_type, exc, tb):
        if isinstance(exc, LabError):
            _print_message(exc)
        else:
            previous(exc_type, exc, tb)

    hook._is_lab_hook = True
    sys.excepthook = hook
