# agent.py

import heapq  # This is used for the priority queue in both algorithms

def heuristic(a, b):
    """
    Calculate the Manhattan distance heuristic between two points (nodes).
    This heuristic is admissible for a 4-connected grid because it never
    overestimates the true cost to reach the goal.
    
    Args:
        a: A tuple representing the coordinates of the first point (r1, c1).
        b: A tuple representing the coordinates of the second point (r2, c2).
        
    Returns:
        The Manhattan distance between the two points.
    """
    (r1, c1) = a
    (r2, c2) = b
    return abs(r1 - r2) + abs(c1 - c2)

def a_star_search(grid):
    """
    Performs A* search to find the most efficient path in the grid.
    A* is an INFORMED search algorithm that uses a heuristic to guide its search.
    f_score = g_score (actual cost) + h_score (heuristic estimate)
    """
    start_node = grid.start
    goal_node = grid.goal
    
    # The priority queue stores tuples of (f_score, g_score, path, current_node)
    # We use a priority queue to always expand the node with the lowest f_score.
    frontier = [(0, 0, [], start_node)]  # (f_score, g_score, path, node)
    heapq.heapify(frontier)
    
    # A set to keep track of nodes we have already visited and processed.
    expanded_nodes = set()
    
    while frontier:
        # Get the node with the lowest f_score from the priority queue
        f_score, g_score, path, current_node = heapq.heappop(frontier)
        
        # If we have reached the goal, we are done. Return the results.
        if current_node == goal_node:
            return {
                "path": path + [current_node],
                "cost": g_score,
                "nodes_expanded": len(expanded_nodes)
            }
        
        # If we have already processed this node, skip it.
        if current_node in expanded_nodes:
            continue
            
        expanded_nodes.add(current_node)
        
        # Explore the neighbors of the current node
        r, c = current_node
        for neighbor in grid.get_neighbors(r, c):
            if neighbor not in expanded_nodes:
                # Calculate the cost to move to the neighbor
                move_cost = grid.get_cost(neighbor[0], neighbor[1])
                new_g_score = g_score + move_cost
                
                # Calculate the f_score for the neighbor
                h_score = heuristic(neighbor, goal_node)
                new_f_score = new_g_score + h_score
                
                # Add the neighbor to the frontier with its new scores and path
                new_path = path + [current_node]
                heapq.heappush(frontier, (new_f_score, new_g_score, new_path, neighbor))
    
    return None  # Return None if no path is found

def uniform_cost_search(grid):
    """
    Performs Uniform-Cost Search (UCS) to find the cheapest path.
    UCS is an UNINFORMED search algorithm. It is essentially A* search
    with a heuristic of 0, meaning it only considers the actual cost (g_score).
    """
    start_node = grid.start
    goal_node = grid.goal
    
    # The priority queue stores tuples of (cost, path, current_node)
    frontier = [(0, [], start_node)]  # (g_score, path, node)
    heapq.heapify(frontier)
    
    expanded_nodes = set()
    
    while frontier:
        # Get the node with the lowest g_score (cost) from the priority queue
        g_score, path, current_node = heapq.heappop(frontier)
        
        # If we have reached the goal, we are done.
        if current_node == goal_node:
            return {
                "path": path + [current_node],
                "cost": g_score,
                "nodes_expanded": len(expanded_nodes)
            }
        
        if current_node in expanded_nodes:
            continue
            
        expanded_nodes.add(current_node)
        
        # Explore neighbors
        r, c = current_node
        for neighbor in grid.get_neighbors(r, c):
            if neighbor not in expanded_nodes:
                # Calculate the new total cost to reach this neighbor
                move_cost = grid.get_cost(neighbor[0], neighbor[1])
                new_g_score = g_score + move_cost
                
                # Add the neighbor to the frontier
                new_path = path + [current_node]
                heapq.heappush(frontier, (new_g_score, new_path, neighbor))
    
    return None  # Return None if no path is found