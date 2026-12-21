"""Assignment 1, set E: runs all 25 root-finding runs and writes
results.csv (one row per run) and steps.csv (step size per iteration, for plots)."""

import cmath
import contextlib
import csv
import io
import math

from bisection import bisection
from false_position import false_position
from fixedpoint import fixed_point
from secant import secant
from newton import newton
from muller import muller


# ===== P1: f(x) = x^3 - 7x^2 + 20x - 24,  g(x) = x - f(x)/5 =====
def f1(x):
    return x**3 - 7*x**2 + 20*x - 24

def df1(x):
    return 3*x**2 - 14*x + 20

def g1(x):
    return x - f1(x) / 5


# ===== P2: f(x) = e^(-x) - 5x,  g(x) = e^(-x)/5 =====
def f2(x):
    return math.exp(-x) - 5*x

def f2c(x):                      # complex version for Muller
    return cmath.exp(-x) - 5*x

def df2(x):
    return -math.exp(-x) - 5

def g2(x):
    return math.exp(-x) / 5


# ===== P3: f(x) = (x - 5)^3,  g(x) = x - f(x) =====
def f3(x):
    return (x - 5)**3

def df3(x):
    return 3*(x - 5)**2

def g3(x):
    return x - f3(x)


# ===== P4: f(x) = arctan(x - 2),  g(x) = x - arctan(x - 2) =====
def f4(x):
    return math.atan(x - 2)

def f4c(x):                      # complex version for Muller
    return cmath.atan(x - 2)

def df4(x):
    return 1 / (1 + (x - 2)**2)

def g4(x):
    return x - f4(x)


# f, f for Muller, f', g, [a, b], x0, extra Muller start
PROBLEMS = [
    dict(name="P1", f=f1, fc=f1,  df=df1, g=g1, a=1.5, b=5,   x0=4.2, extra=(4, 5, 6)),
    dict(name="P2", f=f2, fc=f2c, df=df2, g=g2, a=0,   b=1,   x0=0.5, extra=None),
    dict(name="P3", f=f3, fc=f3,  df=df3, g=g3, a=4,   b=6.5, x0=6.5, extra=None),
    dict(name="P4", f=f4, fc=f4c, df=df4, g=g4, a=-2,  b=8,   x0=0,   extra=None),
]


def fmt(v):
    """Number -> text for the CSV; None -> dash; complex keeps its imaginary part."""
    if v is None:
        return "-"
    if isinstance(v, complex):
        if v.imag == 0:
            return repr(v.real)
        return f"{v.real!r}{v.imag:+}j"
    return repr(v)


def run_one(problem, method, start, func, args, f_res, first_step_iter):
    steps = []
    with contextlib.redirect_stdout(io.StringIO()):   # hide the per-iteration prints
        root, iters, step, status = func(*args, steps=steps)

    residual = None
    if root is not None and not math.isnan(abs(root)):
        residual = abs(f_res(root))

    result = dict(problem=problem, method=method, start=start, root=fmt(root),
                  iterations=iters, final_step=fmt(step), residual=fmt(residual),
                  status=status)
    step_rows = [dict(problem=problem, method=method, iteration=first_step_iter + k, step=repr(s))
                 for k, s in enumerate(steps)]
    return result, step_rows


def main():
    results, all_steps = [], []

    for p in PROBLEMS:
        f, a, b, x0 = p["f"], p["a"], p["b"], p["x0"]
        m = (a + b) / 2
        runs = [
            # method,           start text,                  function,       arguments,                f for residual, first step at
            ("bisection",       f"[{a}, {b}]",               bisection,      (f, a, b),                 f,       2),
            ("false_position",  f"[{a}, {b}]",               false_position, (f, a, b),                 f,       2),
            ("fixed_point",     f"x0={x0}",                  fixed_point,    (f, p["g"], x0),           f,       1),
            ("secant",          f"{a}, {b}",                 secant,         (f, a, b),                 f,       1),
            ("newton",          f"x0={x0}",                  newton,         (f, p["df"], x0),          f,       1),
            ("muller",          f"{a}, {m}, {b}",            muller,         (p["fc"], a, m, b),        p["fc"], 1),
        ]
        if p["extra"] is not None:
            e = p["extra"]
            runs.append(("muller_extra", f"{e[0]}, {e[1]}, {e[2]}", muller, (p["fc"], *e), p["fc"], 1))

        for method, start, func, args, f_res, first in runs:
            row, step_rows = run_one(p["name"], method, start, func, args, f_res, first)
            results.append(row)
            all_steps.extend(step_rows)

    with open("results.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["problem", "method", "start", "root", "iterations",
                                           "final_step", "residual", "status"])
        w.writeheader()
        w.writerows(results)

    with open("steps.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["problem", "method", "iteration", "step"])
        w.writeheader()
        w.writerows(all_steps)

    print(f"{'problem':<8}{'method':<16}{'root':<44}{'iters':>6}  {'final_step':<12}{'residual':<12}status")
    for r in results:
        step = r["final_step"] if r["final_step"] == "-" else f"{float(r['final_step']):.2e}"
        res = r["residual"] if r["residual"] == "-" else f"{float(r['residual']):.2e}"
        print(f"{r['problem']:<8}{r['method']:<16}{r['root']:<44}{r['iterations']:>6}  {step:<12}{res:<12}{r['status']}")
    print(f"\n{len(results)} runs -> results.csv, {len(all_steps)} steps -> steps.csv")


if __name__ == "__main__":
    main()
