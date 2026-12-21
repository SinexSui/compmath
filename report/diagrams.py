"""Method diagrams for the research section (Newton tangents on P1, bisection on P4)."""
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("figures", exist_ok=True)

# ---------- Newton on P1, x0 = 4.2 ----------
f = lambda x: x**3 - 7*x**2 + 20*x - 24
df = lambda x: 3*x**2 - 14*x + 20
xs = [4.2]
for _ in range(2):
    xs.append(xs[-1] - f(xs[-1]) / df(xs[-1]))

fig, ax = plt.subplots(figsize=(4.2, 3.0))
t = np.linspace(2.6, 4.4, 300)
ax.plot(t, f(t), color="black", linewidth=1.6, label="$f(x)$")
ax.axhline(0, color="gray", linewidth=0.8)
colors = ["tab:purple", "tab:red"]
for k in range(2):
    x, xn = xs[k], xs[k + 1]
    tt = np.linspace(xn - 0.1, x + 0.1, 50)
    ax.plot(tt, f(x) + df(x) * (tt - x), "--", color=colors[k], linewidth=1.2,
            label=f"tangent at $x_{k}$, slope {df(x):.2f}")
    ax.plot([x, x], [0, f(x)], ":", color="gray", linewidth=0.8)
    ax.plot(x, f(x), "o", color=colors[k], markersize=4)
for k, x in enumerate(xs):
    ax.plot(x, 0, "|", color="black", markersize=10)
    ax.annotate(f"$x_{k}$", (x, 0), xytext=(x - 0.04, -1.0), fontsize=9)
ax.plot(3, 0, "*", color="tab:green", markersize=10, label="root $r=3$")
ax.set_xlim(2.6, 4.4)
ax.set_ylim(-2.2, 6.5)
ax.set_title(r"Newton: $x_{n+1}=x_n-f(x_n)/f'(x_n)$  (P1)", fontsize=9)
ax.legend(fontsize=7, loc="upper left")
fig.tight_layout()
fig.savefig("figures/diagram_newton.pdf")
fig.savefig("figures/diagram_newton.png", dpi=200)
plt.close(fig)

# ---------- Bisection on P4, [a, b] = [-2, 8] ----------
g = lambda x: math.atan(x - 2)
a, b = -2.0, 8.0
rows = []
for n in range(1, 5):
    c = (a + b) / 2
    rows.append((a, b, c))
    if g(a) * g(c) < 0:
        b = c
    else:
        a = c

fig, ax = plt.subplots(figsize=(4.2, 3.0))
t = np.linspace(-2.3, 8.3, 300)
ax.plot(t, np.arctan(t - 2), color="black", linewidth=1.6, label=r"$f(x)=\arctan(x-2)$")
ax.axhline(0, color="gray", linewidth=0.8)
for n, (a_, b_, c_) in enumerate(rows, start=1):
    y = -1.55 + 0.22 * (n - 1)
    ax.plot([a_, b_], [y, y], color="tab:blue", linewidth=2.2)
    ax.plot(c_, y, "o", color="tab:red", markersize=4)
    ax.annotate(f"$c_{n}={c_:g}$", (c_, y), xytext=(c_ + 0.15, y + 0.03), fontsize=7)
    ax.annotate(f"$[a_{n},b_{n}]$", (b_, y), xytext=(b_ + 0.15, y - 0.05), fontsize=6.5, color="tab:blue")
ax.plot(2, 0, "*", color="tab:green", markersize=10, label="root $r=2$")
ax.set_xlim(-2.5, 9.6)
ax.set_ylim(-1.7, 1.6)
ax.set_title(r"Bisection: $c_n=(a_n+b_n)/2$, keep the half with a sign change (P4)", fontsize=8)
ax.legend(fontsize=7, loc="upper left")
fig.tight_layout()
fig.savefig("figures/diagram_bisection.pdf")
fig.savefig("figures/diagram_bisection.png", dpi=200)
plt.close(fig)
print("diagrams written")
