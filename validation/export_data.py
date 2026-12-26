import csv
from pathlib import Path

from scenarios.simple_environment import create_environment


def export_simulation(
    simulation,
    output_file="simulation_output.csv",
    duration=30.0,
    fps=25
):
    dt = 1.0 / fps
    total_frames = int(duration * fps)

    output_file = Path(output_file)
    count = 0

    with output_file.open("w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "time", "id", "x", "y",
            "vx", "vy", "frame"
        ])

        for frame in range(total_frames + 1):

            # Record current agent states
            for agent in simulation.particles:
                writer.writerow([
                    simulation.elapsed_time,
                    agent.pedestrian_id,
                    agent.position[0],
                    agent.position[1],
                    agent.velocity[0],
                    agent.velocity[1],
                    frame
                ])

                count += 1

            # Stop when all agents have left
            if not simulation.particles:
                break

            if frame == total_frames:
                break

            # Advance simulation using two smaller time steps
            for _ in range(2):
                if simulation.particles:
                    simulation.step(dt / 2)

    print("Simulation export completed.")
    print("Total observations:", count)
    print("Simulation time:", simulation.elapsed_time)
    print("Saved:", output_file)
    print("Units: meters and meters/second")


if __name__ == "__main__":
    simulation = create_environment()

    export_simulation(simulation)