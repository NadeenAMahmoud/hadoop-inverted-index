"""Draws the run time chart: python3 results/plot_results.py (needs matplotlib)"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(HERE, "execution_times.csv")) as f:
    rows = list(csv.DictReader(f))

fig, ax = plt.subplots(figsize=(6, 3))
labels = [r["nodes"] + (" node" if r["nodes"] == "1" else " nodes") for r in rows]
bars = ax.bar(labels, [float(r["seconds"]) for r in rows], width=0.3, color="#257de0")
ax.bar_label(bars, fmt="%.1f", padding=3, color="#191919")
ax.set_title("Job time by cluster size (seconds)", loc="left", color="#191919", fontsize=12, pad=14)
ax.spines[:].set_visible(False)
ax.set_yticks([])
ax.tick_params(length=0, labelcolor="#191919")
fig.savefig(os.path.join(HERE, "execution_times.png"), dpi=150, bbox_inches="tight", facecolor="white")
