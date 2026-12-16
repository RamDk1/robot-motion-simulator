from robot import Robot
import numpy as np

robot = Robot([2,3],[8,8],1)

trajectory = [robot.position.copy()]

while not robot.has_arrived():
    robot.move()
    trajectory.append(robot.position.copy())
    print(robot.position)

array_trajectory = np.array(trajectory)

print("Target Reached!")
print(array_trajectory) 
print("Shape: ", array_trajectory.shape)