"""Smoke tests: the package installs and imports."""

import lab


def test_package_imports():
    assert lab.__name__ == "lab"


def test_package_has_version():
    assert isinstance(lab.__version__, str)
    assert lab.__version__


def test_arm_module_imports():
    from lab import arm

    assert arm.__name__ == "lab.arm"
