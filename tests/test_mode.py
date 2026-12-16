"""Tests for the mode switch (lab/core/mode.py)."""

import inspect

import pytest

import lab
from lab.core import mode
from lab.core.errors import LabError, ModeError


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    monkeypatch.delenv("LAB_SDK_MODE", raising=False)


def test_default_is_mock_when_not_set():
    assert mode.get_mode() == "mock"


def test_empty_value_is_mock(monkeypatch):
    monkeypatch.setenv("LAB_SDK_MODE", "")
    assert mode.get_mode() == "mock"


def test_mock_value(monkeypatch):
    monkeypatch.setenv("LAB_SDK_MODE", "mock")
    assert mode.get_mode() == "mock"


@pytest.mark.parametrize("value", ["MOCK", "Mock", "  mock  "])
def test_mock_ignores_case_and_spaces(monkeypatch, value):
    monkeypatch.setenv("LAB_SDK_MODE", value)
    assert mode.get_mode() == "mock"


def test_unknown_value_gives_clear_error(monkeypatch):
    monkeypatch.setenv("LAB_SDK_MODE", "abc")
    with pytest.raises(ModeError) as error:
        mode.get_mode()
    assert str(error.value) == "LAB_SDK_MODE must be 'mock' or 'ros' (you set 'abc')."


def test_ros_is_not_available_yet(monkeypatch):
    monkeypatch.setenv("LAB_SDK_MODE", "ros")
    with pytest.raises(ModeError) as error:
        mode.get_mode()
    assert "not available yet" in str(error.value)


def test_mode_errors_are_lab_errors(monkeypatch):
    monkeypatch.setenv("LAB_SDK_MODE", "abc")
    with pytest.raises(LabError):
        mode.get_mode()


def test_student_code_cannot_choose_the_mode():
    # Nothing public in `lab` is a function about the mode.
    public_functions = [
        name for name in dir(lab)
        if not name.startswith("_") and inspect.isfunction(getattr(lab, name))
    ]
    assert not any("mode" in name.lower() for name in public_functions)
    # And the mode module has no setter.
    mode_functions = [
        name for name in dir(mode)
        if inspect.isfunction(getattr(mode, name)) and not name.startswith("_")
    ]
    assert mode_functions == ["get_mode"]
