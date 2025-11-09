#Run script 

run.py is the main script.

#How to run:

pip install matplotlib numpy
py run.py          # default: A*


#To run Dijkstra instead of A*,
open run.py and set:

ALGORITHM = "dijkstra"


Keep run.py, mapa.py, and vizualizace.py in the same folder.
The script prints steps, total cost, explored states, and shows the path in a window.

#REPORT.md 

#Title: 
Optimal Path Planning for a Service Robot in a Three-Story Laboratory

#Problem and state space.

The building has three floors, each floor is a 15×15 grid. One position of the robot is described by three numbers: floor, row, and column. The robot can move north, south, east, and west on the same floor. It can go up or down only on elevator cells that are aligned at the same row and column on the floor above or below. Walls are blocked.
Cost model. Every move costs 1. If the robot steps into a cell of zone 2, the move gets an extra cost of 1. If it steps into a cell of zone 3, the move gets an extra cost of 2. Elevator cells behave like normal cells with cost 1 (no extra penalty). In code we simply take “1 plus the penalty of the cell we enter”.

#Algorithms.

We implemented two searches over the same state space and cost model. A* is the informed method that uses a simple estimate of the remaining distance to the goal. Dijkstra is the uninformed baseline that does not use any estimate and explores by increasing path cost.

#Heuristic used by A.*

To estimate how far a position is from the goal, we count how many steps are still needed if we ignore all walls and penalties and only look at how many floors, rows, and columns we need to move. This estimate never claims the goal is closer than it can possibly be, so A* remains both correct and well-guided. Intuitively, it’s the “straight-line in a grid” count: how many simple moves it would take to reach the goal if nothing was in the way.

#Experimental setup.

Start position is (0, 1, 6). Goal position is (2, 1, 13). Elevator moves are allowed only on cells marked 5 and only if the cell above or below is also 5 at the same row and column. The visualizer shows the three floors: walls in black, zone 1 in white, zone 2 in light gray, zone 3 in darker gray, elevators in green, the path in red, and labels S and G.

#Results.

Both algorithms return the same optimal path: 39 steps with a total cost of 63. This total cost matches the rules: there are 39 moves in total, 6 of them enter zone 2 cells (+6), and 9 of them enter zone 3 cells (+18), so 39 + 6 + 18 = 63. In terms of efficiency, A* explored 265 states, while Dijkstra explored 314 states.

#Discussion.

A* finds the same optimal path as Dijkstra but explores fewer states because the estimate helps the search head in the right direction. The path correctly uses the elevators for moving between floors and avoids high-penalty areas when it is worth it. Possible extensions include adding elevator waiting time, handling dynamic obstacles with replanning, and trying slightly stronger but still safe estimates that include a minimal number of required floor changes.
