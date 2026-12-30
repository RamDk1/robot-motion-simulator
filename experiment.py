from main import run_simulation
import numpy as np
import matplotlib.pyplot as plt
import csv

noise_levels = [0.0, 0.1, 0.2, 0.3, 0.4]
num_simulations = 100

mean_rmse_values = []
std_rmse_values = []
success_rate_values = []

mean_distance_values = []
std_distance_values = []
mean_steps_values = []
std_steps_values = []

raw_results = []
summary_results = []

for noise_std in noise_levels:

    rmse_values = []
    successful_missions = 0

    distance_values = []
    steps_values = []

    for i in range(num_simulations):
        results = run_simulation(noise_std=noise_std, seed=i)

        raw_results.append({
            "noise_std": noise_std,
            "seed": i,
            "rmse": results["rmse"],
            "total_distance": results["total_distance"],
            "total_steps": results["total_steps"],
            "mission_completed": results["mission_completed"]
        })

        distance_values.append(results["total_distance"])
        steps_values.append(results["total_steps"])

        if results["mission_completed"]:
            successful_missions += 1

        rmse = results['rmse']
        rmse_values.append(rmse)

    

    mean_distance = np.mean(distance_values)
    std_distance = np.std(distance_values)
    mean_steps = np.mean(steps_values)
    std_steps = np.std(steps_values)

    mean_distance_values.append(mean_distance)
    std_distance_values.append(std_distance)
    mean_steps_values.append(mean_steps)
    std_steps_values.append(std_steps)

    success_rate = (successful_missions/num_simulations)*100
    success_rate_values.append(success_rate)

    rmse_array = np.array(rmse_values)

    mean_rmse = np.mean(rmse_array)
    std_rmse = np.std(rmse_array)
    min_rmse = np.min(rmse_array)
    max_rmse = np.max(rmse_array)
    mean_rmse_values.append(mean_rmse)
    std_rmse_values.append(std_rmse)

    summary_results.append({
        "noise_std": noise_std,
        "num_simulations": num_simulations,
        "mean_rmse": mean_rmse,
        "std_rmse": std_rmse,
        "min_rmse": min_rmse,
        "max_rmse": max_rmse,
        "mean_distance": mean_distance,
        "std_distance": std_distance,
        "mean_steps": mean_steps,
        "std_steps": std_steps,
        "success_rate": success_rate
    })


    print("=" * 40)
    print(f"Mean distance: {mean_distance:.4f}")
    print(f"Standard deviation distance: {std_distance:.4f}")
    print(f"Mean steps: {mean_steps:.4f}")
    print(f"Standard deviation steps: {std_steps:.4f}")
    print(f"Success rate: {success_rate:.2f}%")
    print(f"Number of simulations: {num_simulations}")
    print(f"Noise standar deviation: {noise_std}")
    print(f"Mean RMSE: {mean_rmse:.4f}")
    print(f"Standard deviation of RMSE: {std_rmse:.4f}")
    print(f"Minimum RMSE: {min_rmse:.4f}")
    print(f"Maximum RMSE: {max_rmse:.4f}")
    print("=" * 40)

fig1, ax1 = plt.subplots()

ax1.errorbar(
    noise_levels,
    mean_rmse_values,
    yerr=std_rmse_values,
    marker="o",
    capsize=5,
    label="Mean RMSE ± 1 SD"
)

ax1.set_title("Effect of Motion Uncertainty on Tracking Accuracy")
ax1.set_xlabel("Noise Standard Deviation")
ax1.set_ylabel("Mean RMSE")
ax1.grid(True)
ax1.legend()
fig1.savefig("noise_vs_rmse.png", dpi=300, bbox_inches="tight")

fig2, ax2 = plt.subplots()
ax2.errorbar(
    noise_levels,
    mean_distance_values,
    yerr=std_distance_values,
    marker="o",
    capsize=5,
    label="Mean Distance ± 1 SD"
)
ax2.set_title("Effect of Motion Uncertainty on Travel Distance")
ax2.set_xlabel("Noise Standard Deviation")
ax2.set_ylabel("Mean Travel Distance")
ax2.grid(True)
ax2.legend()
fig2.savefig("noise_vs_distance.png", dpi=300, bbox_inches="tight")

fig3, ax3 = plt.subplots()

ax3.errorbar(
    noise_levels,
    mean_steps_values,
    yerr=std_steps_values,
    marker="o",
    capsize=5,
    label="Mean Steps ± 1 SD"
)

ax3.set_title("Effect of Motion Uncertainty on Navigation Steps")
ax3.set_xlabel("Noise Standard Deviation")
ax3.set_ylabel("Mean Navigation Steps")
ax3.grid(True)
ax3.legend()
fig3.savefig("noise_vs_steps.png", dpi=300, bbox_inches="tight")

plt.show()

with open("experiment_raw.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=raw_results[0].keys()
    )

    writer.writeheader()
    writer.writerows(raw_results)

with open("experiment_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=summary_results[0].keys()
    )

    writer.writeheader()
    writer.writerows(summary_results)

print(mean_rmse_values)
print(std_rmse_values)
