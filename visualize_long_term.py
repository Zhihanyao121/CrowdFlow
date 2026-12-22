
import pickle
import numpy as np
import matplotlib.pyplot as plt

# Read long-term evaluation results
with open("long_term_results.pb", "rb") as f:
    results = pickle.load(f)

# The file stores one dictionary per evaluated method
data = results[0]

thresholds = np.arange(1, 26)

plt.figure(figsize=(10, 6))

# Person trajectory accuracy
for name, key in [
    ("Static - Person", ("static", "person")),
    ("Dynamic - Person", ("dynamic", "person")),
    ("Static - Dense", ("static", "dense_person")),
    ("Dynamic - Dense", ("dynamic", "dense_person")),
]:
    group, trajectory_type = key
    accuracy = np.array(data[group][trajectory_type]) * 100
    plt.plot(thresholds, accuracy, label=name)

plt.axvline(15, linestyle="--", color="gray",
            label="15-pixel threshold")

plt.xlabel("Error Threshold (pixels)")
plt.ylabel("Tracking Accuracy (%)")
plt.title("CrowdFlow - Long-term Tracking Accuracy")
plt.ylim(0, 100)
plt.xticks(range(1, 26, 2))
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("crowdflow_long_term.png", dpi=200)
plt.show()
