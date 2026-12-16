"""Tests for the friendly error messages (lab/core/errors.py)."""

import os
import subprocess
import sys

import pytest

import lab
from lab.core.errors import AngleError, JointError, LabError, ModeError


def run_python(code):
    """Run code in a new Python process and return (returncode, stderr)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        env=env,
        encoding="utf-8",
    )
    return result.returncode, result.stderr


def test_angle_error_message_matches_the_issue_example():
    error = AngleError(3, 120, -90, 90)
    assert str(error) == "Joint 3 can only move between -90° and 90° (you asked for 120°)"


def test_angle_error_shows_whole_floats_without_decimal():
    error = AngleError(3, 120.0, -90.0, 90.0)
    assert str(error) == "Joint 3 can only move between -90° and 90° (you asked for 120°)"


def test_angle_error_keeps_real_decimals():
    error = AngleError(2, 45.5, 0, 40)
    assert "you asked for 45.5°" in str(error)


def test_joint_error_message():
    error = JointError(7, 1, 6)
    assert str(error) == "There is no joint 7. Joints are numbered from 1 to 6."


def test_joint_error_with_text_shows_what_was_given():
    error = JointError("two", 1, 6)
    assert str(error) == "There is no joint 'two'. Joints are numbered from 1 to 6."


def test_errors_keep_their_values():
    error = AngleError(3, 120, -90, 90)
    assert error.joint == 3
    assert error.angle == 120


@pytest.mark.parametrize(
    "error",
    [AngleError(3, 120, -90, 90), JointError(7, 1, 6), ModeError("bad mode")],
)
def test_all_errors_are_lab_errors(error):
    assert isinstance(error, LabError)
    assert isinstance(error, Exception)


def test_lab_error_str_is_the_message():
    assert str(LabError("Something went wrong")) == "Something went wrong"


def test_install_friendly_errors_twice_is_safe():
    lab.install_friendly_errors()
    hook = sys.excepthook
    lab.install_friendly_errors()
    assert sys.excepthook is hook


def test_uncaught_lab_error_shows_only_the_message():
    code = (
        "from lab.core.errors import AngleError\n"
        "raise AngleError(3, 120, -90, 90)\n"
    )
    returncode, stderr = run_python(code)
    assert returncode == 1
    assert stderr.strip() == "Joint 3 can only move between -90° and 90° (you asked for 120°)"
    assert "Traceback" not in stderr


def test_other_errors_still_show_the_traceback():
    code = "import lab\nraise ValueError('oops')\n"
    returncode, stderr = run_python(code)
    assert returncode == 1
    assert "Traceback" in stderr
    assert "ValueError: oops" in stderr
