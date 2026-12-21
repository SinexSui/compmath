"""Step size |x_n - x_(n-1)| against iteration, one plot per problem (log scale).
Reads steps.csv written by run_all.py; zero steps are left out of the log plot."""

import csv
import os
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LABELS = {
    "bisection": "Bisection",
    "false_position": "False position",
    "fixed_point": "Fixed-point",
    "secant": "Secant",
    "newton": "Newton",
    "muller": "Muller",
    "muller_extra": "Muller (extra start 4, 5, 6)",
}
STYLE = {
    "bisection": ("tab:blue", "o"),
    "false_position": ("tab:orange", "s"),
    "fixed_point": ("tab:green", "^"),
    "secant": ("tab:red", "v"),
    "newton": ("tab:purple", "D"),
    "muller": ("tab:brown", "P"),
    "muller_extra": ("tab:gray", "X"),
}
TITLES = {
    "P1": r"P1: $f(x)=x^3-7x^2+20x-24$",
    "P2": r"P2: $f(x)=e^{-x}-5x$",
    "P3": r"P3: $f(x)=(x-5)^3$",
    "P4": r"P4: $f(x)=\arctan(x-2)$",
}

data = defaultdict(lambda: defaultdict(list))
with open("steps.csv") as fh:
    for row in csv.DictReader(fh):
        step = float(row["step"])
        if step > 0:                                  # omit zero steps (log axis)
            data[row["problem"]][row["method"]].append((int(row["iteration"]), step))

os.makedirs("figures", exist_ok=True)
for problem in ["P1", "P2", "P3", "P4"]:
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    for method in LABELS:
        pts = data[problem].get(method)
        if not pts:
            continue
        color, marker = STYLE[method]
        ax.semilogy([p[0] for p in pts], [p[1] for p in pts], marker=marker, markersize=3.5,
                    linewidth=1.2, color=color, label=LABELS[method])
    ax.axhline(1e-9, color="black", linestyle="--", linewidth=0.8, label="tolerance $10^{-9}$")
    ax.set_title(TITLES[problem])
    ax.set_xlabel("iteration $n$")
    ax.set_ylabel(r"step $|x_n - x_{n-1}|$")
    ax.grid(True, which="major", alpha=0.3)
    ax.legend(fontsize=7.5, loc="best")
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(f"figures/steps_{problem}.{ext}", dpi=200)
    plt.close(fig)
    print(f"figures/steps_{problem}.pdf/.png")
