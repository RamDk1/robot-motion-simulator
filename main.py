from robot import Robot
import numpy as np
import matplotlib.pyplot as plt



def calculate_total_distance(trajectory):
    total_distance = 0
    
    for i in range(len(trajectory)-1):
        displacement = trajectory[i+1] - trajectory[i]
        total_distance += np.linalg.norm(displacement)

    return total_distance

def calculate_error_tracking(position, start, end):
    w = position - start
    v = end - start
    t = np.clip(np.dot(w,v) / np.dot(v, v), 0, 1)
    p = start + (t*v)
    error = np.linalg.norm(position - p)
    return error


robot = Robot(
    [2, 3],
    [[8, 3], [8, 5], [2, 5], [2, 7], [8, 7]],
    1
)

trajectory = [robot.position.copy()]

initial_position = robot.position.copy()
tracking_errors = []

while not robot.mission_completed():
    if robot.current_waypoint == 0:
        start = initial_position
    else:
        start = robot.waypoints[robot.current_waypoint - 1]

    end = robot.target

    robot.move()

    error = calculate_error_tracking(robot.position, start, end)
    tracking_errors.append(error)

    if robot.has_arrived():
        robot.next_waypoint()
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

total_distance = calculate_total_distance(array_trajectory)

errors = np.array(tracking_errors)

mean_error = np.mean(errors)
max_error = np.max(errors)
rmse = np.sqrt(np.mean(errors**2))

print("="*40)
print(f"Mean tracking error: {mean_error:.4f}")
print(f"Maximum tracking error: {max_error:.4f}")
print(f"RMSE: {rmse:.4f}")

print("Tracking errors: ", tracking_errors)

print(f"Total distance: {total_distance:.2f}")

#print(array_trajectory) 
print("Target Reached!")
print("Shape: ", array_trajectory.shape)