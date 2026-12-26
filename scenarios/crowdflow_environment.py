import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def create_environment(
    filename="crowdflow_agents.csv",
    start_frame=2,
    fps=25
):
    data = pd.read_csv(filename)

    previous = data[
        data["frame"] == start_frame - 1
    ]

    current = data[
        data["frame"] == start_frame
    ]

    # Match agents between consecutive frames
    matched = current.merge(
        previous[["id", "x", "y"]],
        on="id",
        suffixes=("", "_prev"),
        validate="one_to_one"
    )

    agents = []

    for _, row in matched.iterrows():

        position = np.array([
            row["x"],
            row["y"]
        ])

        velocity = np.array([
            row["x"] - row["x_prev"],
            row["y"] - row["y_prev"]
        ]) * fps

        agents.append({
            "id": int(row["id"]),
            "position": position,
            "velocity": velocity
        })

    if not agents:
        raise ValueError("No matched agents found")

    print("CrowdFlow Environment")
    print("Start frame:", start_frame)
    print("Start time:", start_frame / fps)
    print("Number of agents:", len(agents))
    print("Units: pixels and pixels/second")

    return agents


def visualize_environment(agents):

    positions = np.array([
        agent["position"] for agent in agents
    ])

    velocities = np.array([
        agent["velocity"] for agent in agents
    ])

    plt.figure(figsize=(10, 8))

    plt.scatter(
        positions[:, 0],
        positions[:, 1],
        color="royalblue",
        s=30
    )

    # Arrows represent velocity direction
    plt.quiver(
        positions[:, 0],
        positions[:, 1],
        velocities[:, 0] * 0.5,
        velocities[:, 1] * 0.5,
        angles="xy",
        scale_units="xy",
        scale=1,
        color="red"
    )

    plt.title("CrowdFlow Initial Environment")
    plt.xlabel("X Position (pixels)")
    plt.ylabel("Y Position (pixels)")
    plt.gca().set_aspect("equal")
    plt.gca().invert_yaxis()
    plt.grid(alpha=0.3)

    plt.show()


if __name__ == "__main__":

    agents = create_environment()

    visualize_environment(agents)