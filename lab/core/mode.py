"""Pick the SDK mode: mock (pretend robot) or ros (real robot).

The mode comes from the LAB_SDK_MODE environment variable. It is set by
whoever runs the code (the lab station), never by student code. That is
why there is no function here that sets the mode.
"""

import os

from lab.core.errors import ModeError

ENV_VAR = "LAB_SDK_MODE"
MOCK = "mock"
ROS = "ros"
DEFAULT = MOCK


def get_mode():
    """Return the current mode. Right now that is always "mock".

    - Not set (or empty): mock.
    - "ros": raises ModeError, because ROS 2 mode is not built yet.
    - Anything else: raises ModeError.
    """
    value = os.environ.get(ENV_VAR, "").strip().lower()

    if value == "":
        return DEFAULT
    if value == MOCK:
        return MOCK
    if value == ROS:
        # Remove this error when ROS 2 mode is added, and return ROS.
        raise ModeError(
            "Real robot mode (ros) is not available yet. "
            "Use mock mode for now."
        )
    raise ModeError(
        f"{ENV_VAR} must be 'mock' or 'ros' (you set '{value}')."
    )
