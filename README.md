# Two-Joint Arm Drawing a Square (ROS 2 Jazzy)

This is my beginner mini project. A simulated arm with two joints
draws a square in RViz2.

## Files
- `urdf/arm.urdf` : shape of the arm (links and joints)
- `arm_draw/mover.py` : moves the arm and draws the line
- `launch/arm.launch.py` : starts everything together

## How to run
```bash
cd ~/ros2_ws/src
git clone https://github.com/puneet-cad/ARM_SIMULATION.git arm_draw
cd ~/ros2_ws
colcon build --packages-select arm_draw
source install/setup.bash
ros2 launch ~/ros2_ws/src/arm_draw/launch/arm.launch.py
```

In RViz2:
1. Set Fixed Frame to `base_link`
2. Add > RobotModel, with Description Topic `/robot_description`
3. Add > By topic > `/drawing` > Marker

## How it works
1. The code picks a point on the side of the square.
2. Inverse kinematics changes that point into shoulder and elbow angles.
3. The angles are sent on `/joint_states`, so the arm moves.
4. Each point is added to a green line.

## Problems I faced
- A package was missing (`urdf_tutorial`), so I installed it.
- RViz2 used the `map` frame, so I changed it to `base_link`.
- Typos like `create_publisherr` and `orentation` stopped my node.
- The square did not show until I added the Marker display.

## What I learned
URDF, RViz2, ROS 2 publishers, launch files and basic inverse kinematics.

## Video


https://github.com/user-attachments/assets/29fbe8db-9ac8-49f7-ac72-6c791c009c01







