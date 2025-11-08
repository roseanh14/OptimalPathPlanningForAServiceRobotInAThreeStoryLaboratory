import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

def visualize_map(building, path=None, start=None, goal=None):
    floors = len(building); rows = len(building[0]); cols = len(building[0][0])
    colors = {10:(0,0,0), 5:(0,0.8,0), 1:(1,1,1), 2:(0.8,0.8,0.8), 3:(0.5,0.5,0.5)}
    path_set = set(path) if path else set()

    fig, axes = plt.subplots(1, floors, figsize=(5 * floors, 5))
    if floors == 1: axes = [axes]

    for z, ax in enumerate(axes):
        floor = np.array(building[z])
        rgb = np.zeros((rows, cols, 3), dtype=float)
        for val, rgb_val in colors.items():
            rgb[floor == val] = rgb_val

        # paint path cells on this floor (red)
        for (pz, px, py) in path_set:
            if pz == z:
                rgb[px, py] = (1, 0, 0)

        ax.imshow(rgb, interpolation='none')
        ax.set_title(f"Floor {z}")
        ax.set_xticks([]); ax.set_yticks([])
        if start and start[0] == z:
            ax.text(start[2], start[1], "S", ha="center", va="center", fontsize=14, color="blue", weight="bold")
        if goal and goal[0] == z:
            ax.text(goal[2], goal[1], "G", ha="center", va="center", fontsize=14, color="purple", weight="bold")

    legend = [
        Patch(color=colors[10], label="Wall (10)"),
        Patch(color=colors[1],  label="Zone 1"),
        Patch(color=colors[2],  label="Zone 2 (+1)"),
        Patch(color=colors[3],  label="Zone 3 (+2)"),
        Patch(color=colors[5],  label="Elevator (5)"),
        Patch(color=(1,0,0),    label="Path"),
    ]
    fig.legend(handles=legend, loc="lower center", ncol=6, bbox_to_anchor=(0.5, -0.02))
    plt.tight_layout(); plt.show()
