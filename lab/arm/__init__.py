"""The Robotic Arm: the functions students call.

    from lab import arm

    arm.go_home()
"""

from lab.arm import limits
from lab.core import checks, mode
from lab.core.errors import AngleError, JointError

__all__ = ["go_home", "move_joint", "get_joint_angles", "grab", "release", "wait"]


def _robot():
    """Return the arm for the current mode (see lab/core/mode.py)."""
    current = mode.get_mode()
    if current == mode.MOCK:
        from lab.arm import mock

        return mock.robot
    # get_mode() already stops "ros" with a friendly error. When ros.py is
    # built, return its robot here. Student code does not change.
    raise NotImplementedError(f"The arm does not support {current!r} mode yet.")


def go_home():
    """Move every joint back to 0 degrees, like go_home()."""
    _robot().go_home()


def move_joint(joint, angle):
    """Move one joint to an angle in degrees, like move_joint(1, 45)."""
    checks.check_whole_number("joint", joint)
    if joint not in limits.JOINT_LIMITS:
        raise JointError(joint, limits.FIRST_JOINT, limits.LAST_JOINT)

    checks.check_number("angle", angle)
    lowest, highest = limits.JOINT_LIMITS[joint]
    if not lowest <= angle <= highest:
        raise AngleError(joint, angle, lowest, highest)

    _robot().move_joint(joint, angle)


def get_joint_angles():
    """Return the angle of every joint, like [45, -30, 0, 0, 0, 0]."""
    return _robot().get_joint_angles()


def grab():
    """Close the gripper to hold something, like grab()."""
    _robot().grab()


def release():
    """Open the gripper to let go, like release()."""
    _robot().release()


def wait(seconds):
    """Pause the program for some seconds, like wait(2)."""
    checks.check_number("seconds", seconds)
    checks.check_range("seconds", seconds, 0, limits.MAX_WAIT)
    _robot().wait(seconds)
