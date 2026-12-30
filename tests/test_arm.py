"""Tests for the arm functions in mock mode (lab/arm/)."""

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

from lab import arm
from lab.arm import mock
from lab.core.errors import AngleError, InputError, JointError, ModeError

README = Path(__file__).parent.parent / "README.md"


@pytest.fixture(autouse=True)
def fresh_arm(monkeypatch):
    """Give every test its own arm, in mock mode."""
    monkeypatch.delenv("LAB_SDK_MODE", raising=False)
    monkeypatch.setattr(mock, "robot", mock.MockArm())


def test_readme_example_prints_the_expected_output():
    text = README.read_text(encoding="utf-8")
    section = text.split("## Example student program")[1]
    program = re.search(r"```python\n(.*?)```", section, re.S)[1]
    expected = re.search(r"Mock mode output:\s*```\n(.*?)```", section, re.S)[1]

    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    result = subprocess.run(
        [sys.executable, "-c", program],
        capture_output=True,
        env=env,
        encoding="utf-8",
    )
    assert result.stderr == ""
    assert result.stdout == expected


def test_go_home_sets_every_joint_to_zero():
    for joint in range(1, 6):
        arm.move_joint(joint, 10)
    assert arm.get_joint_angles() == [10] * 5
    arm.go_home()
    assert arm.get_joint_angles() == [0] * 5


def test_changing_the_returned_list_does_not_move_the_arm():
    arm.get_joint_angles()[0] = 99
    assert arm.get_joint_angles() == [0] * 5


def test_grab_and_release_change_the_gripper():
    arm.grab()
    assert mock.robot.gripper_closed is True
    arm.release()
    assert mock.robot.gripper_closed is False


def test_whole_floats_print_without_decimals(capsys):
    arm.move_joint(1, 45.0)
    arm.move_joint(2, 2.5)
    assert capsys.readouterr().out == "[arm] joint 1 → 45°\n[arm] joint 2 → 2.5°\n"


def test_wait_prints_and_pauses(monkeypatch, capsys):
    pauses = []
    monkeypatch.setattr(mock.time, "sleep", pauses.append)
    arm.wait(1)
    arm.wait(0.5)
    assert pauses == [1, 0.5]
    assert capsys.readouterr().out == "[arm] waiting 1 second\n[arm] waiting 0.5 seconds\n"


@pytest.mark.parametrize("joint", [0, 6, -1])
def test_bad_joint_number(joint):
    with pytest.raises(JointError):
        arm.move_joint(joint, 0)


# The SO-ARM101 ranges: joint, lowest angle, highest angle.
ARM_RANGES = [(1, -110, 110), (2, -100, 100), (3, -96, 96), (4, -95, 95), (5, -157, 162)]


@pytest.mark.parametrize("joint, lowest, highest", ARM_RANGES)
def test_angles_at_the_limit_are_allowed(joint, lowest, highest):
    for angle in (lowest, highest):
        arm.move_joint(joint, angle)
        assert arm.get_joint_angles()[joint - 1] == angle


@pytest.mark.parametrize("joint, lowest, highest", ARM_RANGES)
def test_angle_out_of_range(joint, lowest, highest):
    for angle in (lowest - 0.5, highest + 1):
        with pytest.raises(AngleError):
            arm.move_joint(joint, angle)


@pytest.mark.parametrize("joint", ["one", 1.5, True, None, [1]])
def test_joint_with_the_wrong_type(joint):
    with pytest.raises(InputError, match="joint must be a whole number"):
        arm.move_joint(joint, 45)


@pytest.mark.parametrize("angle", ["45", True, None, float("nan"), float("inf")])
def test_angle_with_the_wrong_type(angle):
    with pytest.raises(InputError, match="angle must be a number"):
        arm.move_joint(1, angle)


@pytest.mark.parametrize("seconds", [-1, 3601, "2", None, True, float("nan")])
def test_bad_wait(monkeypatch, seconds):
    monkeypatch.setattr(mock.time, "sleep", lambda _: pytest.fail("it paused"))
    with pytest.raises(InputError, match="seconds must be"):
        arm.wait(seconds)


def test_bad_input_does_nothing(capsys):
    with pytest.raises(AngleError):
        arm.move_joint(1, 500)
    assert arm.get_joint_angles() == [0] * 5
    assert capsys.readouterr().out == ""


def test_arm_functions_use_the_mode_switch(monkeypatch):
    monkeypatch.setenv("LAB_SDK_MODE", "ros")
    with pytest.raises(ModeError):
        arm.go_home()
