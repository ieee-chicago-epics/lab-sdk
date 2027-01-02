"""The pretend arm: keeps joint angles and the gripper state, and prints each action."""

import time

from lab.arm.limits import JOINT_LIMITS


def _say(text):
    """Print one action, like: [arm] going home"""
    line = f"[arm] {text}"
    try:
        print(line)
    except UnicodeEncodeError:
        # Some old consoles cannot show the arrow or the degree sign.
        print(line.replace("→", "->").replace("°", " degrees"))


def _plain(number):
    """Show whole numbers without a decimal part: 45.0 -> 45."""
    return int(number) if number == int(number) else number


class MockArm:
    """A pretend arm. ros.py will have a class with the same methods."""

    def __init__(self):
        self._angles = {joint: 0 for joint in JOINT_LIMITS}
        self.gripper_closed = False

    def go_home(self):
        for joint in self._angles:
            self._angles[joint] = 0
        _say("going home")

    def move_joint(self, joint, angle):
        self._angles[joint] = _plain(angle)
        _say(f"joint {joint} → {_plain(angle)}°")

    def get_joint_angles(self):
        # A new list each time, so changing it does not move the arm.
        return list(self._angles.values())

    def grab(self):
        self.gripper_closed = True
        _say("gripper closed")

    def release(self):
        self.gripper_closed = False
        _say("gripper opened")

    def wait(self, seconds):
        unit = "second" if seconds == 1 else "seconds"
        _say(f"waiting {_plain(seconds)} {unit}")
        time.sleep(seconds)


# The one pretend arm that a student program controls.
robot = MockArm()
