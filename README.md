# lab-sdk

The Python library students use to program the robots in the **Remote Robotics Learning Lab**, part of an EPICS in IEEE project with the IEEE Chicago Section.

Students are high school beginners. The SDK gives them simple functions like `move_joint()` and `grab()`, and hides all of the robotics complexity underneath.

---

## Where this fits

```
 Student writes code          lab-station runs it                 Robot
 in lab-web's editor   ──▶    in a fresh container   ──▶   SDK ──▶ driver ──▶ motors
 (using this SDK)             (SDK pre-installed)
```

- Students **write** code with these functions in the browser editor (`lab-web`).
- The code **runs** on the robot's station computer, inside a container that has this SDK installed (`lab-station`).
- **Mock mode first:** functions print what the robot would do, so everything works without hardware.
- **Real mode later:** the same functions send commands to the robot over ROS 2. Student code doesn't change when we switch.

---

## Example student program

```python
from lab import arm

arm.go_home()
arm.move_joint(1, 45)        # rotate the base 45 degrees
arm.move_joint(2, -30)
arm.grab()
print(arm.get_joint_angles())
arm.release()
arm.go_home()
```

Mock mode output:

```
[arm] going home
[arm] joint 1 → 45°
[arm] joint 2 → -30°
[arm] gripper closed
[0, 45, -30, 0, 0, 0]
[arm] gripper opened
[arm] going home
```

---

## What to build

### Milestone 1: robotic arm, mock mode

| # | Feature | Details |
|---|---|---|
| 1 | **Package setup** | Installable Python package named `lab`. |
| 2 | **Arm functions** | `go_home()`, `move_joint(joint, angle)`, `get_joint_angles()`, `grab()`, `release()`, `wait(seconds)`. |
| 3 | **Mock mode** | Keeps a pretend arm state, prints each action and returns realistic values. |
| 4 | **Friendly errors** | Clear messages for beginners, e.g. `Joint 3 can only move between -90° and 90° (you asked for 120°)`. No long stack traces for common mistakes. |
| 5 | **Input checks** | Check joint numbers, angle ranges and argument types before doing anything. |
| 6 | **Mode switch** | Mode is chosen by the environment (`LAB_SDK_MODE=mock` or `ros`), never by student code. |
| 7 | **Docstrings** | Every function documented in simple language, with an example. These will become the help panel in `lab-web`. |
| 8 | **Example programs** | A few short example programs for the arm. |
| 9 | **Tests** | Tests for every function in mock mode. |

### Later

- **ROS 2 mode** for the real arm (the same functions, sending commands to the robot driver)
- Functions for the **mBot2** (`move_forward()`, `turn()`, `read_distance()`, `follow_line()`, and so on)
- Functions for the **self-driving vehicle** (driving, LiDAR, camera)
- Sensor reading functions for the sensor dashboard
- Tutorials and challenges for the curriculum

---

## Important rules for the SDK

- **Students never see ROS.** All robot-specific code stays inside the SDK.
- **Safety limits are enforced by the robot driver, not the SDK.** The SDK checks inputs to give friendly errors, but it is not a safety boundary.
- **The same function names in mock and real mode.** A program that works in mock mode should work on the real robot.
- **Keep it simple.** If a high school beginner can't understand a function from its name and one example, simplify it.

---

## Tech stack

| Tech | Used for |
|---|---|
| **Python 3.12** | The SDK |
| **pytest** | Tests |
| **rclpy (ROS 2 Jazzy)** (later) | Real mode, talking to the robot driver |

---

## Suggested structure

```
lab-sdk/
├── lab/
│   ├── __init__.py
│   ├── arm.py           arm functions (public)
│   ├── errors.py        friendly error messages
│   ├── _mode.py         picks mock or ros
│   ├── _mock/           mock robot state + printing
│   └── _ros/            real robot (later)
├── examples/            example student programs
├── tests/
├── pyproject.toml
└── README.md
```

---

## Getting started

_To be filled in once the project is set up (Python version, install, run the examples and tests)._

---

## Ground rules

- All changes go through a **pull request** and are reviewed before merging.
- Keep PRs small: one feature or fix each.
- **Never commit secrets.** This repo is public.
- Adding or renaming a student-facing function is a big change, because lessons and student code depend on it. Agree on it first.
