"""Arm limits: the joints and the angle range of each one, in degrees.

These are only for friendly error messages. The robot driver enforces the
real safety limits.
"""

# joint number: (lowest angle, highest angle)
# To add, remove or change a joint, edit only this table.
# The ranges are starting values, to be confirmed on the real arm.
JOINT_LIMITS = {
    1: (-110, 110),  # base
    2: (-100, 100),  # shoulder
    3: (-90, 90),    # elbow
    4: (-90, 90),    # wrist bend
    5: (-150, 150),  # wrist roll
    6: (-90, 90),    # placeholder until the sixth joint is confirmed
}

FIRST_JOINT = min(JOINT_LIMITS)
LAST_JOINT = max(JOINT_LIMITS)

# The longest wait() allowed, in seconds (one hour).
MAX_WAIT = 3600
