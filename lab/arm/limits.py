"""Arm limits: the joints and the angle range of each one, in degrees.

The arm is the SO-ARM101: 5 joints plus a gripper. The gripper is not a
joint here, because students use grab() and release() for it.

The ranges come from the arm's official model file (so101_new_calib.urdf in
TheRobotStudio/SO-ARM100), rounded towards zero to whole degrees. They are
only for friendly error messages. The robot driver enforces the real safety
limits.
"""

# joint number: (lowest angle, highest angle)
# To add, remove or change a joint, edit only this table.
JOINT_LIMITS = {
    1: (-110, 110),  # base (shoulder_pan)
    2: (-100, 100),  # shoulder (shoulder_lift)
    3: (-96, 96),    # elbow (elbow_flex)
    4: (-95, 95),    # wrist bend (wrist_flex)
    5: (-157, 162),  # wrist roll (wrist_roll)
}

FIRST_JOINT = min(JOINT_LIMITS)
LAST_JOINT = max(JOINT_LIMITS)

# The longest wait() allowed, in seconds (one hour).
MAX_WAIT = 3600
