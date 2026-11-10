"""Generate original teaching figures and verify the manuscript's examples.

Run with Python 3, NumPy and Matplotlib. No paper figure/data is reproduced.
"""
from pathlib import Path
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
COLORS = ["#59677B", "#007F86", "#D1842E"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "savefig.facecolor": "white"})

# Equal-amplitude counterpropagating paths with reference phase difference pi.
x = np.linspace(0, .5, 1001)  # x / wavelength
h = np.exp(2j * np.pi * x) - np.exp(-2j * np.pi * x)
power = np.abs(h) ** 2
assert np.isclose(power[0], 0) and np.isclose(power[500], 4)
fig, ax = plt.subplots(figsize=(9, 4.6), layout="constrained")
ax.plot(x, power, color=COLORS[1], lw=3)
ax.scatter([0, .25], [0, 4], s=65, color=COLORS[2], zorder=3)
ax.annotate("Destructive combining", (0, 0), (.035, .8),
            arrowprops={"arrowstyle": "->", "color": COLORS[0]})
ax.annotate("Constructive combining", (.25, 4), (.295, 3.35),
            arrowprops={"arrowstyle": "->", "color": COLORS[0]})
ax.set(xlabel=r"Antenna displacement $x/\lambda$",
       ylabel=r"Channel power $|h(x)|^2$ (normalized)",
       title="Position changes the relative phase of two paths",
       xlim=(-.01, .51), ylim=(-.15, 4.5), xticks=[0, .125, .25, .375, .5])
ax.grid(alpha=.18)
fig.savefig(ASSETS / "two_path_position.png", dpi=190)
plt.close(fig)

# Independent assumed candidate rates; these are not samples of the curve above.
distance_m = np.array([0, .001, .005])
speed_m_s = .1
move_s = distance_m / speed_m_s
rate = np.array([2., 3., 5.])
durations_s = [.02, .1, .2]
expected = [[2., 1.5, np.nan], [2., 2.7, 2.5], [2., 2.85, 3.75]]
names = ["Stay", "Nearby", "Farther"]
rows = []
fig, axes = plt.subplots(1, 3, figsize=(11, 4.8), sharey=True,
                         layout="constrained")
for ax, duration, target in zip(axes, durations_s, expected):
    feasible = move_s < duration
    avg = np.where(feasible, (1 - move_s / duration) * rate, np.nan)
    np.testing.assert_allclose(avg, target, equal_nan=True)
    bars = ax.bar(names, np.nan_to_num(avg), color=COLORS, width=.65)
    for i, (bar, value) in enumerate(zip(bars, avg)):
        if np.isfinite(value):
            ax.text(bar.get_x() + bar.get_width()/2, value+.08,
                    f"{value:g}", ha="center", fontweight="bold")
        else:
            ax.text(i, .18, "Not reachable\nin this block", ha="center", fontsize=9)
        rows.append({"block_ms": duration*1000, "candidate": names[i],
                     "distance_mm": distance_m[i]*1000,
                     "move_ms": move_s[i]*1000, "rate_bit_s_Hz": rate[i],
                     "feasible": bool(feasible[i]),
                     "payload_bit_Hz": (duration-move_s[i])*rate[i] if feasible[i] else "",
                     "average_bit_s_Hz": value if feasible[i] else ""})
    winner = names[int(np.nanargmax(avg))]
    ax.set(title=f"Block: {duration*1000:g} ms\nBest candidate: {winner}", ylim=(0, 4.3))
    ax.grid(axis="y", alpha=.18)
    ax.set_axisbelow(True)
axes[0].set_ylabel("Average spectral efficiency (bit/s/Hz)")
fig.suptitle("The best candidate changes with the time budget", fontsize=15)
fig.supxlabel("Assumed data-phase rates: 2 / 3 / 5 bit/s/Hz; movement: 0 / 10 / 50 ms\n"
              "Original teaching example; not experimental results", fontsize=10)
fig.savefig(ASSETS / "movement_tradeoff.png", dpi=190)
plt.close(fig)

with (ASSETS / "teaching_example.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows({key: round(value, 12) if isinstance(value, (float, np.floating)) else value
                      for key, value in row.items()} for row in rows)

def payload(duration, candidate):
    return (duration-move_s[candidate])*rate[candidate]

assert np.isclose(payload(.03, 0), payload(.03, 1))
assert np.isclose(payload(.11, 1), payload(.11, 2))
print("Generated two figures and CSV; numeric examples and switching points verified.")
