# run.py

import sys
import time
from environment import Grid
from agent import a_star_search, uniform_cost_search

def main():
    """
    The main function to run the delivery agent planner.
    It takes a map file as a command-line argument, runs the search algorithms,
    and prints the results.
    """
    # --- 1. Argument Parsing ---
    # Check if the user has provided the map file path as an argument.
    if len(sys.argv) != 2:
        print("Usage: python run.py <path_to_map_file>")
        sys.exit(1) # Exit the script if the argument is missing.
        
    map_filepath = sys.argv[1]
    
    # --- 2. Environment Loading ---
    # Create an instance of the Grid class from the provided map file.
    print(f"Loading map from {map_filepath}...")
    try:
        grid = Grid(map_filepath)
        print("Map loaded successfully.")
        print(f"Start: {grid.start}, Goal: {grid.goal}\n")
    except FileNotFoundError:
        print(f"Error: The file '{map_filepath}' was not found.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred while loading the map: {e}")
        sys.exit(1)

    # --- 3. Run A* Search (Informed) ---
    print("--- Running A* Search (Informed) ---")
    start_time_astar = time.time()
    result_astar = a_star_search(grid)
    end_time_astar = time.time()
    
    if result_astar:
        print(f"Path Found: {result_astar['path']}")
        print(f"Total Cost: {result_astar['cost']}")
        print(f"Nodes Expanded: {result_astar['nodes_expanded']}")
        print(f"Time Taken: {end_time_astar - start_time_astar:.6f} seconds\n")
    else:
        print("No path found by A* Search.\n")

    # --- 4. Run Uniform-Cost Search (Uninformed) ---
    print("--- Running Uniform-Cost Search (Uninformed) ---")
    start_time_ucs = time.time()
    result_ucs = uniform_cost_search(grid)
    end_time_ucs = time.time()

    if result_ucs:
        print(f"Path Found: {result_ucs['path']}")
        print(f"Total Cost: {result_ucs['cost']}")
        print(f"Nodes Expanded: {result_ucs['nodes_expanded']}")
        print(f"Time Taken: {end_time_ucs - start_time_ucs:.6f} seconds\n")
    else:
        print("No path found by Uniform-Cost Search.\n")

# This standard Python construct ensures that the main() function is called
# only when this script is executed directly.
if __name__ == "__main__":
    main()