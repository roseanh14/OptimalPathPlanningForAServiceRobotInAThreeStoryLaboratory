from mapa import get_map
from vizualizace import visualize_map 

ALGORITHM = "astar"   # u can try dijkstra too

START = (0, 1, 6)
GOAL  = (2, 1, 13)

ZONE_PENALTY = {1: 0, 2: 1, 3: 2, 5: 0}  

# Allowed moves on the same floor
MOVES_2D = [
    ("N", 0, -1, 0),
    ("S", 0,  1, 0),
    ("W", 0,  0,-1),
    ("E", 0,  0, 1),
]

# Vertical moves (only on elevators 5, aligned across floors)
MOVES_Z = [
    ("U",  1, 0, 0),
    ("D", -1, 0, 0),
]

def in_bounds(building, z, x, y):
    floors = len(building)
    rows   = len(building[0])
    cols   = len(building[0][0])
    return 0 <= z < floors and 0 <= x < rows and 0 <= y < cols

def is_wall(building, z, x, y):
    return building[z][x][y] == 10

def is_elevator(building, z, x, y):
    return building[z][x][y] == 5

def step_cost(building, z_to, x_to, y_to):
    #Each step costs 1 + zone penalty of the TARGET cell
    val = building[z_to][x_to][y_to]
    return 1 + ZONE_PENALTY.get(val, 0)

def neighbors(building, state):   
    #Rules:
    #  - N,S,E,W on the same floor if target is not a wall.
    # - U/D only from elevator to elevator at the same (row,col) across floors.
    z, x, y = state
    rows = len(building[0]); cols = len(building[0][0])

    for name, dz, dx, dy in MOVES_2D:
        nz, nx, ny = z + dz, x + dx, y + dy
        if 0 <= nx < rows and 0 <= ny < cols and not is_wall(building, nz, nx, ny):
            yield (nz, nx, ny), name, step_cost(building, nz, nx, ny)

    # Vertical moves (only if current is elevator and target is elevator too)
    if is_elevator(building, z, x, y):
        for name, dz, dx, dy in MOVES_Z:
            nz, nx, ny = z + dz, x + dx, y + dy
            if in_bounds(building, nz, nx, ny) and is_elevator(building, nz, nx, ny):
                yield (nz, nx, ny), name, step_cost(building, nz, nx, ny)

def manhattan_3d(a, b):
    z1, x1, y1 = a
    z2, x2, y2 = b
    return abs(z1 - z2) + abs(x1 - x2) + abs(y1 - y2)


def reconstruct(came_from, action_from, start, goal, total_cost, explored):
    path = []
    actions = []
    cur = goal
    while cur is not None:
        path.append(cur)
        actions.append(action_from[cur])
        cur = came_from[cur]
    path.reverse()
    actions.reverse()
    if actions and actions[0] is None:
        actions = actions[1:]  # first action is None at the start
    return path, actions, total_cost, explored


#  Dijkstra 
def dijkstra(building, start, goal):
    import heapq
    pq = []
    heapq.heappush(pq, (0.0, start))     
    g = {start: 0.0}
    came_from = {start: None}
    action_from = {start: None}
    explored = 0

    while pq:
        cost_so_far, current = heapq.heappop(pq)
        explored += 1
        if current == goal:
            return reconstruct(came_from, action_from, start, goal, g[goal], explored)

        for nxt, act, c in neighbors(building, current):
            new_cost = g[current] + c
            if new_cost < g.get(nxt, float("inf")):
                g[nxt] = new_cost
                came_from[nxt] = current
                action_from[nxt] = act
                heapq.heappush(pq, (new_cost, nxt))

    return None, None, float("inf"), explored


# A* 
def astar(building, start, goal):
    import heapq
    pq = []
    g = {start: 0.0}
    came_from = {start: None}
    action_from = {start: None}
    explored = 0

    heapq.heappush(pq, (manhattan_3d(start, goal), start))

    while pq:
        f_cur, current = heapq.heappop(pq)
        explored += 1
        if current == goal:
            return reconstruct(came_from, action_from, start, goal, g[goal], explored)

        for nxt, act, c in neighbors(building, current):
            new_cost = g[current] + c
            if new_cost < g.get(nxt, float("inf")):
                g[nxt] = new_cost
                came_from[nxt] = current
                action_from[nxt] = act
                f_nxt = new_cost + manhattan_3d(nxt, goal)
                heapq.heappush(pq, (f_nxt, nxt))

    return None, None, float("inf"), explored


# cost breakdown for the report 
def analyze_cost(building, path):
    zone2 = zone3 = 0
    steps = max(0, len(path) - 1)
    for (z, x, y) in path[1:]:  
        val = building[z][x][y]
        if val == 2: zone2 += 1
        if val == 3: zone3 += 1
    recomputed = steps + zone2*1 + zone3*2
    print("\nCost breakdown:")
    print(f"  steps = {steps}, zone2 steps = {zone2}, zone3 steps = {zone3}")
    print(f"  recomputed total = {recomputed}")


def main():
    building = get_map()

    print("=== Building info ===")
    print(f"Floors: {len(building)} | Size per floor: {len(building[0])} x {len(building[0][0])}")
    print(f"Start: {START} | Goal: {GOAL} | Algorithm: {ALGORITHM}")

    # Run the chosen algorithm
    if ALGORITHM == "dijkstra":
        path, actions, total_cost, explored = dijkstra(building, START, GOAL)
    else:
        path, actions, total_cost, explored = astar(building, START, GOAL)

    if not path:
        print("No path found.")
        return

    # Print results
    print(f"\nPath length (steps): {len(path) - 1}")
    print(f"Total cost: {total_cost:.2f}")
    print(f"Explored states: {explored}")
    print("\nActions:")
    print(" ".join(actions))

    # detailed cost analysis
    analyze_cost(building, path)

    # Show the path in red + S/G labels
    visualize_map(building, path=path, start=START, goal=GOAL)


if __name__ == "__main__":
    main()
