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

def run_simulation(noise_std=0.2, seed=None):

    robot = Robot(
    [2, 3],
    [[8, 3], [8, 5], [2, 5], [2, 7], [8, 7]],
    1,
    noise_std=noise_std,
    arrival_tolerance=0.2,
    seed=seed
    )

    trajectory = [robot.position.copy()]

    initial_position = robot.position.copy()
    tracking_errors = []

    max_steps = 1000
    steps = 0

    while not robot.mission_completed() and steps < max_steps:
        if robot.current_waypoint == 0:
            start = initial_position
        else:
            start = robot.waypoints[robot.current_waypoint - 1]

        end = robot.target

        robot.move()
        steps += 1

        error = calculate_error_tracking(robot.position, start, end)
        tracking_errors.append(error)

        if robot.has_arrived():
            robot.next_waypoint()
        trajectory.append(robot.position.copy())

    array_trajectory = np.array(trajectory)
    planned_trajectory = np.vstack((initial_position, robot.waypoints))
    total_distance = calculate_total_distance(array_trajectory)
    errors = np.array(tracking_errors)
    mean_error = np.mean(errors)
    max_error = np.max(errors)
    rmse = np.sqrt(np.mean(errors**2))

    mission_completed = robot.mission_completed()

    results = {
        "actual_trajectory": array_trajectory,
        "planned_trajectory": planned_trajectory,
        "tracking_errors": errors,
        "mean_error": mean_error,
        "max_error": max_error,
        "rmse": rmse,
        "total_distance": total_distance,
        "total_steps": steps,
        "mission_completed": mission_completed
    }

    return results

if __name__ == "__main__":

    results = run_simulation(noise_std=0.2, seed=42)

    array_trajectory = results["actual_trajectory"]
    planned_trajectory = results["planned_trajectory"]

    x = array_trajectory[:,0]
    y = array_trajectory[:,1]

    x_plan = planned_trajectory[:,0]
    y_plan = planned_trajectory[:,1]

    fig, ax = plt.subplots()

    ax.set_title("Robot Trajectory Tracking")
    ax.set_xlabel("X position")
    ax.set_ylabel("Y position") 
    ax.grid(True)

    ax.plot(x_plan,y_plan, marker="o", label="Planned trajectory", zorder=2, linestyle="--")
    ax.plot(x,y, marker="o", label="Actual trajectory", zorder=2)
    ax.scatter(x[-1], y[-1],color="red",s=45, label="Ending Postion", zorder=3)
    ax.scatter(x[0],y[0],color="green",s=45, label="Starting Position", zorder=3)

    ax.legend()
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 12)
    ax.set_aspect("equal")

    fig.savefig("trajectory.png", dpi=300, bbox_inches="tight")

    plt.show()

    print("="*40)
    print(f"Total steps: {results['total_steps']}")
    print(f"Mission completed: {results['mission_completed']}")
    print(f"Mean tracking error: {results['mean_error']:.4f}")
    print(f"Maximum tracking error: {results['max_error']:.4f}")
    print(f"RMSE: {results['rmse']:.4f}")
    print(f"Total distance: {results['total_distance']:.2f}")
    print("="*40)