from robot import Robot
import numpy as np
import matplotlib.pyplot as plt

robot = Robot([2,3],[1,10],0)

trajectory = [robot.position.copy()]

while not robot.has_arrived():
    robot.move()
    trajectory.append(robot.position.copy())
    print(robot.position)

array_trajectory = np.array(trajectory)

x = array_trajectory[:,0]
y = array_trajectory[:,1]

fig, ax = plt.subplots()

ax.set_title("Robot motion simulator")
ax.set_xlabel('x label') 
ax.set_ylabel('y label') 
ax.grid(True)

ax.plot(x,y, marker="o", label="Trajectory")
ax.scatter(x[-1], y[-1],color="red",s=45, label="Ending Postion")
ax.scatter(x[0],y[0],color="green",s=45, label="Starting Position")

ax.legend()
ax.set_xlim(0, 12)
ax.set_ylim(0, 12)
ax.set_aspect("equal")

fig.savefig("trajectory.png", dpi=300, bbox_inches="tight")

plt.show()

print(array_trajectory) 
print("Target Reached!")
print("Shape: ", array_trajectory.shape)