import heapq
import random
import time

GRID_SIZE = 70

def heuristic(a, b):
    """Manhattan distance heuristic for grid movement."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def generate_grid(density):
    """Generates a 70x70 grid with obstacles based on density level."""
    grid = set()
    for x in range(GRID_SIZE):
        for y in range(GRID_SIZE):
            if random.random() < density:
                grid.add((x, y))
    return grid

def a_star_static(start, goal, obstacles):
    """A* Search for optimal pathfinding."""
    frontier = [(0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}
    nodes_expanded = 0

    while frontier:
        _, current = heapq.heappop(frontier)
        nodes_expanded += 1

        if current == goal:
            break

        # Check 4 directional neighbors
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            next_node = (current[0] + dx, current[1] + dy)
            
            # Check boundaries and obstacles
            if 0 <= next_node[0] < GRID_SIZE and 0 <= next_node[1] < GRID_SIZE:
                if next_node not in obstacles:
                    new_cost = cost_so_far[current] + 1
                    
                    if next_node not in cost_so_far or new_cost < cost_so_far[next_node]:
                        cost_so_far[next_node] = new_cost
                        priority = new_cost + heuristic(goal, next_node)
                        heapq.heappush(frontier, (priority, next_node))
                        came_from[next_node] = current

    # Reconstruct path
    current = goal
    path = []
    if goal not in came_from:
        return [], nodes_expanded # No path found
        
    while current != start:
        path.append(current)
        current = came_from[current]
    path.append(start)
    path.reverse()
    
    return path, nodes_expanded

if __name__ == "__main__":
    start_node = (0, 0)
    goal_node = (69, 69)
    densities = {"Low (10%)": 0.1, "Medium (25%)": 0.25, "High (40%)": 0.40}
    
    print("--- UGV Static Obstacle Navigation (70x70 km) ---")
    
    for level, density in densities.items():
        obstacles = generate_grid(density)
        # Ensure start and goal are free
        obstacles.discard(start_node)
        obstacles.discard(goal_node)
        
        start_time = time.time()
        path, nodes = a_star_static(start_node, goal_node, obstacles)
        exec_time = time.time() - start_time
        
        print(f"\nDensity Level: {level}")
        print("Measures of Effectiveness (MoE):")
        if path:
            print(f"  - Path Length: {len(path) - 1} km")
            print(f"  - Nodes Expanded: {nodes}")
            print(f"  - Execution Time: {exec_time:.4f} seconds")
        else:
            print("  - Status: Goal Unreachable (blocked by obstacles)")
