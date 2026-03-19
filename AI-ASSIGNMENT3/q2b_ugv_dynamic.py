import random
from q2a_ugv_static import a_star_static, heuristic  # Reuses A* logic from previous file

GRID_SIZE = 70

def simulate_dynamic_environment(start, goal, true_obstacles):
    """Simulates UGV navigating and replanning when hitting unknown obstacles."""
    current_pos = start
    known_obstacles = set()  # UGV's internal map (starts empty)
    actual_path_taken = [current_pos]
    total_replans = 0

    while current_pos != goal:
        # Plan path based on currently *known* obstacles
        planned_path, _ = a_star_static(current_pos, goal, known_obstacles)
        
        if not planned_path:
            return actual_path_taken, total_replans, False # Trapped
            
        # Try to execute the plan step-by-step
        next_step = planned_path[1] # Index 0 is current_pos
        
        # Sensor Check: Is the next step actually blocked in the real world?
        if next_step in true_obstacles:
            # Dynamic obstacle detected! Update map and replan next loop
            known_obstacles.add(next_step)
            total_replans += 1
        else:
            # Move forward safely
            current_pos = next_step
            actual_path_taken.append(current_pos)

    return actual_path_taken, total_replans, True

if __name__ == "__main__":
    start_node = (0, 0)
    goal_node = (69, 69)
    
    # The 'True' world map with obstacles (unknown to the UGV initially)
    true_environment = set()
    for x in range(GRID_SIZE):
        for y in range(GRID_SIZE):
            if random.random() < 0.20: # 20% obstacle density
                true_environment.add((x, y))
                
    true_environment.discard(start_node)
    true_environment.discard(goal_node)

    print("--- UGV Dynamic Obstacle Navigation ---")
    print("UGV is moving through a fog-of-war environment...")
    
    path, replans, success = simulate_dynamic_environment(start_node, goal_node, true_environment)
    
    print("\nMeasures of Effectiveness (MoE):")
    if success:
        print(f"  - Actual Distance Traveled: {len(path) - 1} km")
        print(f"  - Replanning Triggered: {replans} times")
        print("  - Status: Successfully navigated dynamic environment!")
    else:
        print("  - Status: Mission Failed. UGV became completely boxed in.")
