# Project 1: Autonomous Delivery Agent

This project implements and compares pathfinding algorithms for an autonomous delivery agent in a 2D grid city.

## Dependencies
* Python 3.x

## File Structure
* `run.py`: The main script to execute the planner.
* `agent.py`: Contains the implementations of A* Search and Uniform-Cost Search.
* `environment.py`: Contains the `Grid` class for loading and representing the map.
* `maps/`: A folder containing all the map files (`.txt`).

## How to Run the Project
1.  Open a terminal or command prompt.
2.  Navigate to the root directory of the project (`AI_Delivery_Agent/`).
3.  Run the main script with the path to the map file you want to use.

### Examples:
To run on the small map:
```bash
python run.py maps/small_map.txt
```

To run on the large map:
```bash
python run.py maps/large_map.txt
```