# Run Script

## Overview
`run.py` is the main entry point for the project. It orchestrates loading the map, running the selected search algorithm, and visualizing results.

## How to Run
```bash
pip install matplotlib numpy
python run.py            # default: A*
```

## Using Dijkstra Instead of A*
Open `run.py` and set:
```python
ALGORITHM = "astar"   # u can try dijkstra too
```

## Expected File Layout
Keep the following files in the same folder:
- `run.py`
- `mapa.py`
- `vizualizace.py`

## What the Script Outputs
The script prints:
- step-by-step progress,
- total path cost,
- number of explored states,
- and displays the final path in a window.

---

# REPORT

# Optimal Path Planning for a Service Robot in a Three-Story Laboratory

## Problem and State Space
The building has three floors, each floor is a **15×15** grid. One position of the robot is described by three numbers: **floor**, **row**, and **column**.  
The robot can move **north, south, east, and west** on the same floor. It can go **up or down only on elevator cells** that are aligned at the same row and column on the floor above or below. **Walls are blocked.**

### Cost Model
- Every move costs **1**.
- Entering a cell in **zone 2** adds an extra cost of **+1**.
- Entering a cell in **zone 3** adds an extra cost of **+2**.
- **Elevator cells** behave like normal cells with cost **1** (no extra penalty).  
In code, we simply take “**1 plus the penalty of the cell we enter**”.

## Algorithms
We implemented two searches over the same state space and cost model:
- **A\***: informed search using a simple estimate of the remaining distance to the goal.
- **Dijkstra**: uninformed baseline that does not use any estimate and explores by increasing path cost.

## Heuristic Used by A\*
To estimate how far a position is from the goal, we count how many steps are still needed **if we ignore all walls and penalties** and only look at how many **floors, rows, and columns** we need to move. This estimate never claims the goal is closer than it can possibly be, so **A\*** remains both **correct** and **well-guided**. Intuitively, it’s the “straight-line in a grid” count: how many simple moves it would take to reach the goal **if nothing was in the way**.

## Experimental Setup
- **Start**: `(0, 1, 6)`  
- **Goal**: `(2, 1, 13)`  
- **Elevators**: moves are allowed only on cells marked **5**, and only if the cell above or below is also **5** at the same row and column.
- **Visualization**: three floors displayed with  
  - walls in **black**,  
  - zone 1 in **white**,  
  - zone 2 in **light gray**,  
  - zone 3 in **darker gray**,  
  - elevators in **green**,  
  - the path in **red**, and labels **S** and **G**.

## Results
Both algorithms return the **same optimal path**: **39 steps** with a **total cost of 63**.  
This total cost matches the rules:
- 39 moves in total
- 6 moves enter **zone 2** cells (**+6**)
- 9 moves enter **zone 3** cells (**+18**)

So, **39 + 6 + 18 = 63**.

In terms of efficiency:
- **A\*** explored **265** states
- **Dijkstra** explored **314** states

## Discussion
**A\*** finds the same optimal path as Dijkstra but explores **fewer states** because the estimate helps the search head in the right direction. The path correctly uses the **elevators** for moving between floors and **avoids high‑penalty areas** when it is worth it. Possible extensions include adding **elevator waiting time**, handling **dynamic obstacles with replanning**, and trying slightly **stronger but still admissible** estimates that include a minimal number of required floor changes.
