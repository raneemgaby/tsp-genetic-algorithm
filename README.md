# TSP Hybrid Genetic Algorithm (`berlin52`)

A Python implementation of a hybrid Genetic Algorithm combined with 2-opt local search to solve the 52-city Traveling Salesperson Problem on the `berlin52.tsp` dataset.

## Overview

The script parses 2D city coordinates from `berlin52.tsp`, evolves a population of 100 candidate tours using rank-based and roulette-wheel selection, cycle crossover, insert/random-slide mutations, elitism, and 2-opt edge-swapping, and visualizes both route evolution and convergence using `matplotlib`.

## Key Features

- **TSP Dataset Parser:** Reads node coordinates from `berlin52.tsp` between `NODE_COORD_SECTION` and `EOF`.
- **Hybrid Selection & Elitism:** Combines 50% rank-based selection and 50% fitness-proportionate (roulette-wheel) selection while carrying over the best route each generation.
- **Permutation Operators:** Preserves valid city tours using cycle crossover alongside insert and random-slide mutations.
- **2-opt Local Search:** Applies 2-opt refinement to 10% of each generation to untangle crossing edges and accelerate convergence.
- **Stopping Criterion & Visualization:** Stops early after 5 consecutive iterations without improvement (up to 100 generations) and renders live route updates plus a final convergence graph.

## Project Structure

- `tsp_genetic_algorithm.py` — Main Genetic Algorithm, 2-opt local search, and `matplotlib` visualization script.
- `berlin52.tsp` — 52-city TSP coordinate benchmark file.

## Requirements

- Python 3.x
- `matplotlib`

Install dependencies:

```bash
pip install matplotlib