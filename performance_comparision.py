import matplotlib.pyplot as plt

# Execution times in seconds
methods = ["Sequential", "MPI Parallel"]
execution_times = [0.4897, 0.4098]

# Create performance graph
plt.figure(figsize=(9, 5))

bars = plt.bar(methods, execution_times)

plt.title("HPC Cyber Attack Detection - Performance Comparison")
plt.xlabel("Processing Method")
plt.ylabel("Execution Time (Seconds)")

plt.bar_label(bars, fmt="%.4f sec")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig("performance_comparison.png", dpi=300)

plt.show()