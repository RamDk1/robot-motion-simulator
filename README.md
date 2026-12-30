# Robot Motion Simulator

A 2D robot motion simulator built from scratch using Python, NumPy, and SciPy to explore the mathematical and computational foundations of autonomous robot navigation under motion uncertainty.

This project serves as an experimental baseline for future work in autonomous navigation, robotics, and artificial intelligence for planetary exploration.

## Research Question

How does motion uncertainty affect the tracking accuracy and navigation efficiency of an autonomous robot?

## Current Features

### Robot Navigation

- 2D vector-based movement
- Euclidean distance calculation
- Direction vector normalization
- Speed control and input validation
- Configurable arrival tolerance
- Multi-waypoint navigation
- Lawnmower survey trajectory
- Trajectory recording and visualization
- Mission completion detection

### Motion Uncertainty

- Gaussian motion noise
- Configurable noise standard deviation
- Seed-based reproducibility
- Independent random number generation

### Performance Evaluation

- Point-to-segment tracking error
- Mean and maximum tracking error
- Root Mean Square Error (RMSE)
- Total travel distance
- Total navigation steps
- Mission success rate

### Experimental Analysis

- Monte Carlo simulations
- Statistical analysis across multiple noise levels
- RMSE distribution histograms
- Performance visualization with standard deviation error bars
- Raw and summarized CSV data export

## Simulation Example

Comparison between the planned survey trajectory and the actual robot trajectory.

![Robot Trajectory](trajectory.png)

## Experimental Methodology

A Monte Carlo experiment was conducted to evaluate navigation performance under different levels of motion uncertainty.

| Parameter | Value |
|---|---|
| Noise distribution | Gaussian |
| Noise mean | 0 |
| Noise standard deviations | 0.0, 0.1, 0.2, 0.3, 0.4 |
| Simulations per noise level | 100 |
| Total simulations | 500 |
| Random seeds | 0–99 |
| Planned travel distance | 22 units |
| Arrival tolerance | 0.2 units |
| Maximum navigation steps | 1000 |

The same set of random seeds was used across noise levels to support reproducible comparisons.

## Experimental Results

| Noise STD | Mean RMSE | Mean Distance | Mean Steps | Success Rate |
|---:|---:|---:|---:|---:|
| 0.0 | 0.0000 | 22.00 | 22.00 | 100% |
| 0.1 | 0.1210 | 22.30 | 23.61 | 100% |
| 0.2 | 0.2338 | 25.45 | 30.31 | 100% |
| 0.3 | 0.3569 | 34.08 | 42.14 | 100% |
| 0.4 | 0.4770 | 50.12 | 59.28 | 100% |

### Tracking Accuracy

![Noise vs RMSE](noise_vs_rmse.png)

Tracking RMSE increases approximately linearly with motion uncertainty across the tested noise levels.

### Travel Distance

![Noise vs Distance](noise_vs_distance.png)

The average travel distance exhibits nonlinear growth as motion uncertainty increases.

### Navigation Steps

![Noise vs Steps](noise_vs_steps.png)

Higher levels of motion uncertainty require additional navigation steps to complete the mission.

Error bars represent one standard deviation above and below the mean across simulations.

## Conclusion

All 500 simulated missions were successfully completed under the tested conditions. However, increasing motion uncertainty significantly reduced navigation efficiency.

At the highest tested noise level:

- Average travel distance increased by approximately 128%.
- Average navigation steps increased by approximately 169%.
- Tracking accuracy decreased.
- Navigation performance became more variable.

These results demonstrate that mission success alone is insufficient to evaluate navigation efficiency.

## Limitations

- The robot operates in a simplified 2D environment.
- The navigation algorithm assumes perfect knowledge of the robot's current position.
- Motion uncertainty is modeled using additive Gaussian noise.
- Physical dynamics and sensor uncertainty are not explicitly modeled.
- Obstacles and collision avoidance are not implemented.
- Energy consumption is not directly measured.

## Project Structure

| File | Description |
|---|---|
| `robot.py` | Robot motion and waypoint navigation logic |
| `main.py` | Simulation execution and performance evaluation |
| `experiment.py` | Monte Carlo experiments and statistical analysis |
| `experiment_raw.csv` | Individual simulation results |
| `experiment_summary.csv` | Aggregated experimental statistics |
| `requirements.txt` | Python dependencies |

## Technologies

- Python
- NumPy
- SciPy
- Matplotlib

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run an individual simulation:

```bash
python main.py
```

Run the Monte Carlo experiment:

```bash
python experiment.py
```

## Future Work

- ROS 2 integration
- RViz visualization
- Gazebo physics-based simulation
- Obstacle detection and avoidance
- Autonomous path planning using A*
- State estimation using Kalman filters
- Computer vision and terrain perception
- Adaptive robotic exploration

## Status

Version 0.2 | Experimental baseline implemented.

## Author

Ramses Rodriguez Barroso

Research interests: Artificial Intelligence, Autonomous Robotics, and Space Exploration.