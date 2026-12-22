
import matplotlib.pyplot as plt

# Results from short_term_results.tex
categories = [
    "FG Static",
    "BG Static",
    "FG Dynamic",
    "BG Dynamic",
    "FG All",
    "BG All",
    "All"
]

epe = [0.737, 0.441, 0.996, 2.491, 0.867, 1.466, 0.872]

plt.figure(figsize=(11, 5))
plt.bar(categories, epe)

plt.title("CrowdFlow - Farneback Optical Flow Evaluation")
plt.xlabel("Evaluation Category")
plt.ylabel("Endpoint Error (EPE)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("crowdflow_epe.png", dpi=200)
plt.show()
