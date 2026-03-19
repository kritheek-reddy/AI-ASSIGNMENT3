# Advanced Search Algorithms & Autonomous Navigation

**Author:** Kritheek  
**Roll Number:** SE24UCSE040  
**Department:** Computer Science & Engineering  
**Institution:** Mahindra University  

---

## 📌 Project Overview
This repository contains a comprehensive suite of Python implementations focusing on **Informed and Uninformed Search Strategies**. The project explores the application of state-space search for national logistics and the implementation of autonomous pathfinding for Unmanned Ground Vehicles (UGV) in complex battlefield environments.

---

## 📂 Project Structure & Logic

### 1. Dijkstra’s Algorithm: National Road Network Routing
**File:** `q1_dijkstra_india.py`

In the field of Artificial Intelligence, Dijkstra’s algorithm is formally recognized as **Uniform-Cost Search (UCS)**. While standard Breadth-First Search (BFS) identifies the path with the fewest steps, UCS identifies the path with the lowest cumulative cost.

* **Core Logic:** The algorithm maintains a "frontier" of nodes, expanding the node $n$ that has the lowest path cost $g(n)$ from the start node. 
* **Implementation:** Utilizes a **Min-Priority Queue** (`heapq`) to ensure $O(\log V)$ efficiency for node extraction.
* **Domain Application:** The script maps a graph of major Indian cities (Delhi, Mumbai, Bangalore, etc.) with real-world road distances to calculate the mathematically optimal route for long-distance transit.

---

### 2. UGV Navigation: Static Obstacle Avoidance (A* Search)
**File:** `q2a_ugv_static.py`

This module simulates an autonomous robot navigating a **70x70 km battlefield**. To achieve the shortest path in a grid-based spatial map, we implement **A* Search**, which enhances Dijkstra’s algorithm by adding a heuristic component.

* **Mathematical Foundation:** A* evaluates nodes based on the function:
  $$f(n) = g(n) + h(n)$$
  Where $g(n)$ is the actual cost to reach the node and $h(n)$ is the estimated cost to the goal.
* **Heuristic Choice:** We utilize the **Manhattan Distance** ($|x_1 - x_2| + |y_1 - y_2|$), which is both "admissible" (never overestimates) and "consistent" for 4-directional grid movement.
* **Experimental Density Testing:** The UGV is tested against three randomized obstacle configurations:
    * **Low Density (10%):** Validates basic pathfinding and optimality.
    * **Medium Density (25%):** Tests the algorithm’s ability to navigate moderate clutter.
    * **High Density (40%):** Evaluates performance in "maze-like" conditions where the goal may be nearly inaccessible.

**Measures of Effectiveness (MoE):**
1. **Path Optimality:** The total distance of the resulting path.
2. **Search Efficiency:** Total number of nodes expanded (memory/time footprint).
3. **Robustness:** Success rate across varying obstacle densities.

---

### 3. UGV Navigation: Dynamic & Unknown Environments
**File:** `q2b_ugv_dynamic.py`

In real-world scenarios, obstacles are not known *a-priori* and can move or appear suddenly. This module addresses pathfinding under the **"Fog of War"** constraint.

* **Strategic Approach:** **Incremental Replanning.**
    * The UGV begins with an optimistic global plan (assuming the path is clear).
    * It utilizes a "sensor range" to check the immediate next cell in the grid.
    * If a dynamic obstacle is encountered, the UGV logs the obstacle to its internal memory and triggers a **re-calculation of the A* path** from its current coordinates.
* **Dynamic MoE:**
    * **Replan Frequency:** Counts how many times the UGV was forced to halt and recalculate.
    * **Traversal Delay:** The difference in path length compared to a scenario where all obstacles were known from the start.

---

## 📊 Summary of Findings
The results demonstrate that while **Dijkstra** is essential for static, non-spatial graphs (like city networks), **A*** is significantly more efficient for spatial navigation due to its goal-oriented heuristic. Furthermore, the **Dynamic Replanning** agent showcases how autonomous systems can successfully navigate unpredictable environments by balancing global planning with local sensory feedback.
