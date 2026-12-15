# lab-sdk

The Python library students use to program the robots in the **Remote Robotics Learning Lab**, part of an EPICS in IEEE project with the IEEE Chicago Section.

Students are high school beginners. The SDK gives them simple functions like `move_joint()` and `grab()`, and hides all of the robotics complexity underneath.

---

## About the project

The **Remote Robotics Learning Lab** lets high school students program real robots from anywhere, using only a school Chromebook and a web browser. The robots live in one lab. Students sign in, pick a robot, write Python in the browser, press Run and watch the robot move on a live camera feed. Between sessions every robot resets itself, so the lab runs **with no one in the room**.

### The three tracks

Students move through three kinds of robots, from beginner to advanced:

| Track | Level | Stations | What's at each station | What students learn |
|---|---|---|---|---|
| **Maze Robot** | Entry | 5 | A Makeblock mBot2 | Motor control, sensors, line following, obstacle avoidance |
| **Robotic Arm** | Intermediate | 2 | Two 6-axis SO-ARM101 arms (one leader, one follower) and a depth camera | Pick-and-place, inverse kinematics, leader/follower imitation learning |
| **Self-Driving Vehicle** | Advanced | 3 | A self-built 1/10 scale RC truck with a Jetson Orin Nano Super, 360° LiDAR, a camera and wireless charging | SLAM navigation and deep-learning visual driving through an obstacle course |

Students choose a track, and the system gives them any free station in it.

### How the repos fit together

| Repo | Role |
|---|---|
| [`lab-web`](https://github.com/ieee-chicago-epics/lab-web) | The website students, teachers and admins use |
| [`lab-server`](https://github.com/ieee-chicago-epics/lab-server) | The backend: sign-in, sessions, code checks, station control, health and alerts |
| [`lab-station`](https://github.com/ieee-chicago-epics/lab-station) | Runs on each robot's computer: runs student code safely, drives the robot and resets it |
| [`lab-sdk`](https://github.com/ieee-chicago-epics/lab-sdk) | The Python library students use to control the robots |

```
 Student browser ──▶ lab-web ──▶ lab-server ──▶ lab-station (one per robot) ──▶ Robot
                                                  runs student code that uses lab-sdk
```

### Design rules

- **No human in the room.** Every station resets its robot and its surroundings, recharges, checks itself and recovers from crashes on its own. A person is only called when automatic recovery fails.
- **A reset isn't done until it's verified.** A station is only offered to the next student after a camera check confirms everything is back at the start.
- **Safety is enforced on the robot side.** Student code can only *ask* the robot to move. A trusted driver on the station enforces speed, position and time limits.
- **Every run starts clean.** Student code runs in a fresh, locked-down container that is deleted afterwards.
- **Every failure has a fallback:** take the station out of service safely and alert someone.

The first milestone builds the full loop on the Robotic Arm, using a mock station until the hardware is ready. The Maze Robot and the Self-Driving Vehicle follow.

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

## The finished repo

When everything is built, `lab-sdk` is one Python package, `lab`, with a module for each track. It is pre-installed in every student container, and the same student code works in mock mode and on the real robot.

- **`lab.mbot` (Maze Robot):** driving and turning, distance and line sensors, and helpers like `move_forward()`, `turn()`, `read_distance()`, `follow_line()` and obstacle avoidance.
- **`lab.arm` (Robotic Arm):** joint control, the gripper, moving to a position (inverse kinematics) and pick-and-place helpers, reading joint angles and the camera, and recording and replaying demonstrations from the leader arm (imitation learning).
- **`lab.vehicle` (Self-Driving Vehicle):** steering and speed, LiDAR scans, camera frames and navigation helpers.
- **Two modes, same code:** mock mode prints what the robot would do (for development and practice), and ROS 2 mode sends commands to the station's robot driver.
- **Beginner-friendly:** simple function names, clear errors for wrong input, and every function documented with an example. Input checks are for friendly feedback; the robot driver still enforces the real safety limits.
- **Sensor readings** that also feed the sensor dashboard in the browser.
- **Tutorials and challenges** for each track that get harder step by step:
  - Maze Robot: motor control and sensors, then line following and obstacle avoidance, then pathfinding and maze races.
  - Robotic Arm: single joints, then coordinated moves, then pick-and-place with inverse kinematics, then teaching the arm by demonstration.
  - Self-Driving Vehicle: basic driving, then SLAM-based navigation with LiDAR, then deep-learning visual driving.
- **Autocomplete and help** in the browser editor, generated from the SDK's docstrings.

---

## What to build

### Milestone 1: all three tracks, mock mode

The arm, mBot and vehicle functions are built in parallel, on the shared `core/` (mode switch, friendly errors, input checks).

| # | Feature | Details |
|---|---|---|
| 1 | **Package setup** | Installable Python package named `lab`. |
| 2 | **Arm functions** | `go_home()`, `move_joint(joint, angle)`, `get_joint_angles()`, `grab()`, `release()`, `wait(seconds)`. |
| 2b | **mBot functions** | Driving, turning, distance and line sensors (function list agreed on its issue first). |
| 2c | **Vehicle functions** | Driving, steering, LiDAR and position (function list agreed on its issue first). |
| 3 | **Mock mode** | Keeps a pretend robot state for each track, prints each action and returns realistic values. |
| 4 | **Friendly errors** | Clear messages for beginners, e.g. `Joint 3 can only move between -90° and 90° (you asked for 120°)`. No long stack traces for common mistakes. |
| 5 | **Input checks** | Check numbers, ranges and argument types before doing anything (e.g. joint numbers and angles for the arm). |
| 6 | **Mode switch** | Mode is chosen by the environment (`LAB_SDK_MODE=mock` or `ros`), never by student code. |
| 7 | **Docstrings** | Every function documented in simple language, with an example. These will become the help panel in `lab-web`. |
| 8 | **Example programs** | A few short example programs for each track. |
| 9 | **Tests** | Tests for every function in mock mode. |

### Later

- **ROS 2 mode** for the real robots (the same functions, sending commands to the robot driver)
- Camera functions for the self-driving vehicle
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

## Structure

Each track has its own folder, and everything shared lives in `core/`.

```
lab-sdk/
├── lab/
│   ├── __init__.py
│   ├── core/               shared by every track (not for student code)
│   │   ├── errors.py       friendly errors (LabError and friends)
│   │   ├── mode.py         reads LAB_SDK_MODE, picks mock or ros
│   │   └── checks.py       shared input checks (types, ranges)
│   ├── arm/                Robotic Arm
│   │   ├── __init__.py     the functions students call: go_home(), move_joint(), ...
│   │   ├── limits.py       joint numbers and angle ranges
│   │   ├── mock.py         pretend arm: keeps state, prints each action
│   │   └── ros.py          real arm through the station's driver (later)
│   ├── mbot/               Maze Robot, same four files (later)
│   └── vehicle/            Self-Driving Vehicle, same four files (later)
├── examples/               example student programs
├── tests/
├── pyproject.toml
└── README.md
```

- **Students import their track:** `from lab import arm`, `from lab import mbot` or `from lab import vehicle`. The track's `__init__.py` holds the public functions and their docstrings.
- **Each public function** checks its inputs (with `limits.py` and `core/checks.py`), then calls the robot that `core/mode.py` picked.
- **`mock.py` and `ros.py` have the same methods,** so a program that works in mock mode works on the real robot.
- **`ros.py` imports ROS only when it is used,** so mock mode works on any laptop.
- **Milestone 1 fills in `core/` and all three track folders,** in mock mode.

---

## Getting started

You need **Python 3.12** or newer.

```bash
git clone https://github.com/ieee-chicago-epics/lab-sdk.git
cd lab-sdk

python3.12 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -e ".[dev]"
```

Check that it works:

```bash
python -c "from lab import arm"   # no output means it installed
pytest                            # runs the tests
```

Because it is installed with `-e`, changes you make in `lab/` take effect without reinstalling.

---

## Ground rules

- All changes go through a **pull request** and are reviewed before merging.
- Keep PRs small: one feature or fix each.
- **Never commit secrets.** This repo is public.
- Adding or renaming a student-facing function is a big change, because lessons and student code depend on it. Agree on it first.
