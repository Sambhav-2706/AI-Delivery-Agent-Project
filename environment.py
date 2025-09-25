# environment.py

class Grid:
    def __init__(self, map_filepath):
        """Initializes the grid environment from a file."""
        self.grid = []
        self.costs = {}
        self.start = None
        self.goal = None
        self.width = 0
        self.height = 0
        self.load_map(map_filepath)

    def load_map(self, map_filepath):
        """Loads a map from a text file."""
        with open(map_filepath, 'r') as f:
            for r, line in enumerate(f):
                row = []
                # Clean up the line and split by spaces
                clean_line = line.strip().split()
                if not self.width:
                    self.width = len(clean_line)
                for c, char in enumerate(clean_line):
                    # Store special locations
                    if char == 'S':
                        self.start = (r, c)
                        self.costs[(r, c)] = 1 # Default cost for start
                    elif char == 'G':
                        self.goal = (r, c)
                        self.costs[(r, c)] = 1 # Default cost for goal
                    elif char == 'X':
                        # 'X' represents an obstacle, we can mark it as impassable
                        self.costs[(r, c)] = float('inf')
                    else:
                        # Store the movement cost from the file
                        self.costs[(r, c)] = int(char)
                    row.append(char)
                self.grid.append(row)
        self.height = len(self.grid)

    def is_obstacle(self, r, c):
        """Check if a cell is an obstacle."""
        return self.grid[r][c] == 'X'

    def get_cost(self, r, c):
        """Get the movement cost of a cell."""
        return self.costs.get((r, c), float('inf'))

    def get_neighbors(self, r, c):
        """Gets valid neighbors (4-connected)."""
        # As per the project, the agent can move 4-connected (up/down/left/right)
        neighbors = []
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]: # Right, Left, Down, Up
            nr, nc = r + dr, c + dc
            # Check if the neighbor is within grid bounds
            if 0 <= nr < self.height and 0 <= nc < self.width and not self.is_obstacle(nr, nc):
                neighbors.append((nr, nc))
        return neighbors