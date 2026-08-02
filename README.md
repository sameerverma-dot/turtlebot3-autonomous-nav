As the name suggests, this project is about building an autonomous obstacle avoidance robot in a simulated environment.

It mainly consists of 4 things, namely ROS 2, SLAM, Gazebo and Nav2, and that's how they work together.

Gazebo fakes the LiDAR, and the SLAM receives it. The LiDAR itself doesn't know how the map looks; it's just a measurement of distances. Then the SLAM turns those measurements into a map and the robot pose. Nav2 takes the map, robot pose and goal, and computes the velocity at that instant. Then it goes back to Gazebo, which fakes the LiDAR and drives with that information.

Despite the name, ROS 2 is not an operating system. It's a medium that lets multiple nodes talk to each other.

Gazebo is the simplest one here. It's a robot simulator and is the source of all sensor data.

SLAM is "Simultaneous Localization and Mapping." As the name suggests, its main work is to build the map and estimate the robot pose, as the robot doesn't know these by itself.

Nav2 is what moves the robot automatically. As the SLAM builds the map live, Nav2 plans on it as it fills in. It sees, plans, controls and moves. As simple as that.
