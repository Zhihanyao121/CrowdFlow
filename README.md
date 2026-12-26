This is the code for ClowFlow Research Group
# CrowdFlow Research Project

## Project Overview

This research project focuses on crowd dynamics, agent-based
simulation, and crowd movement prediction.

The objective is to develop an independent crowd simulation model
and compare the simulation results with the TUB CrowdFlow
ground-truth dataset.

## Research Objectives

1. Extract pedestrian position and velocity data from CrowdFlow.
2. Simulate crowd movement in a simplified environment.
3. Develop an agent-based simulation for CrowdFlow environments.
4. Compare simulation results with ground-truth data.
5. Explore probabilistic models for crowd movement prediction.

## Requirements

- Python 3
- NumPy
- Matplotlib
- Pandas
- TUB CrowdFlow Dataset

## Installation

1. Install NumPy: `python -m pip install numpy`
2. Install Matplotlib: `python -m pip install matplotlib`
3. Install Pandas: `python -m pip install pandas`

Or install all required Python packages for the current research modules:

`python -m pip install numpy matplotlib pandas`

Download the TUB CrowdFlow dataset from:

https://github.com/tsenst/CrowdFlow

Extract the dataset into the project root directory.

The dataset is excluded from this repository due to its size.

## Current Progress

- [x] CrowdFlow position and velocity extraction for IM01
- [x] CSV data conversion and loading
- [x] SPH-based crowd simulation integration
- [x] Simplified environment simulation
- [x] Interactive crowd visualization
- [x] Constant velocity prediction baseline
- [x] Simulation data export
- [ ] Complete CrowdFlow environment integration
- [ ] Simulation and reference data comparison
- [ ] Probabilistic graphical model implementation

## How to Run

1. Extract CrowdFlow position and velocity data:

   `python -m data_processing.crowdflow_to_csv`

2. Run the simplified crowd simulation:

   `python -m scenarios.simple_environment`

3. Run the baseline crowd movement prediction:

   `python -m crowd_prediction.prediction`

4. Export simulation position and velocity data:

   `python -m validation.export_data`

5. Initialize and visualize the CrowdFlow environment:

   `python -m scenarios.crowdflow_environment`

## Preliminary Experimental Results

Dataset: IM01

| Metric | Result |
|---|---:|
| Total tracked pedestrians | 185 |
| Total trajectory observations | 28,527 |
| Total frames | 300 |
| Frame rate | 25 FPS |
| Number of predictions | 28,157 |
| Mean prediction error | 0.2153 pixels |

The current prediction model uses a constant velocity approach
to predict pedestrian positions one frame into the future.

These results represent preliminary baseline prediction performance.

## Current Limitations

- The current SPH model uses a simplified simulation environment.
- CrowdFlow data uses pixels, while simulation data uses meters.
- Coordinate and unit alignment is required before model comparison.
- Full CrowdFlow simulation integration is still under development.
- The probabilistic graphical model has not yet been implemented.

## Future Work

1. Integrate CrowdFlow data into the agent-based simulation.
2. Align coordinate systems and measurement units.
3. Compare simulated trajectories with ground-truth trajectories.
4. Develop a probabilistic crowd movement model.
5. Evaluate prediction accuracy over longer time periods.

## References

1. TUB CrowdFlow Dataset and Benchmark:
   https://github.com/tsenst/CrowdFlow

2. Daphne Koller and Nir Friedman.
   Probabilistic Graphical Models: Principles and Techniques.
   MIT Press, 2009.

