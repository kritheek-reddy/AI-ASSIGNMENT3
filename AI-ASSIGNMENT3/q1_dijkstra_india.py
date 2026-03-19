import heapq

# Approximate road distances between major Indian cities (in km)
india_map = {
    'Delhi': {'Jaipur': 280, 'Agra': 230, 'Mumbai': 1400},
    'Jaipur': {'Delhi': 280, 'Ahmedabad': 660},
    'Agra': {'Delhi': 230, 'Lucknow': 330},
    'Lucknow': {'Agra': 330, 'Kolkata': 1000},
    'Ahmedabad': {'Jaipur': 660, 'Mumbai': 520},
    'Mumbai': {'Delhi': 1400, 'Ahmedabad': 520, 'Pune': 150, 'Hyderabad': 710},
    'Pune': {'Mumbai': 150, 'Hyderabad': 560, 'Bangalore': 840},
    'Hyderabad': {'Mumbai': 710, 'Pune': 560, 'Bangalore': 570, 'Chennai': 630},
    'Bangalore': {'Pune': 840, 'Hyderabad': 570, 'Chennai': 350},
    'Chennai': {'Hyderabad': 630, 'Bangalore': 350, 'Kolkata': 1670},
    'Kolkata': {'Lucknow': 1000, 'Chennai': 1670}
}

def dijkstra_search(graph, start, goal):
    """Uniform-Cost Search to find the shortest path."""
    # Priority queue stores (cumulative_cost, current_node, path)
    frontier = [(0, start, [])]
    explored = set()

    while frontier:
        cost, current_city, path = heapq.heappop(frontier)

        if current_city in explored:
            continue
            
        explored.add(current_city)
        path = path + [current_city]

        if current_city == goal:
            return cost, path

        for neighbor, distance in graph.get(current_city, {}).items():
            if neighbor not in explored:
                heapq.heappush(frontier, (cost + distance, neighbor, path))

    return float('inf'), []

if __name__ == "__main__":
    start_city = 'Delhi'
    goal_city = 'Chennai'
    
    print(f"--- Uniform-Cost Search (Dijkstra) ---")
    print(f"Finding optimal route from {start_city} to {goal_city}...\n")
    
    total_cost, optimal_path = dijkstra_search(india_map, start_city, goal_city)
    
    if optimal_path:
        print(f"Shortest Path: {' -> '.join(optimal_path)}")
        print(f"Total Distance: {total_cost} km")
    else:
        print("No route found.")
