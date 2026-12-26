from crowd_dynamics.solver import CrowdSimulation
from crowd_dynamics.visualization import run_animation


def create_environment():
    simulation = CrowdSimulation(
        width=20.0,
        height=20.0,
        number_of_particles=30,
        exit_width=2.4,
        random_seed=42
    )

    return simulation


def main():
    simulation = create_environment()

    print("Simple Crowd Simulation")
    print("Room size:", simulation.width, "x", simulation.height)
    print("Number of agents:", simulation.number_of_particles)

    run_animation(simulation)


if __name__ == "__main__":
    main()