"""lab: the student Python SDK for the Remote Robotics Learning Lab.

Students use it like this:

    from lab import arm

    arm.go_home()
"""

from lab.core.errors import (
    AngleError,
    InputError,
    JointError,
    LabError,
    ModeError,
    install_friendly_errors,
)

__version__ = "0.1.0"

install_friendly_errors()