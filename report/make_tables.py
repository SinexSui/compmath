"""Builds the appendix tables (results_table.tex, verify_table.tex) from ../results.csv."""
import csv
import math

import numpy as np
from scipy.optimize import brentq

NAMES = {"bisection": "Bisection", "false_position": "False position", "fixed_point": "Fixed-point",
         "secant": "Secant", "newton": "Newton", "muller": "M\\\"uller",
         "muller_extra": "M\\\"uller (extra)"}

rows = list(csv.DictReader(open("../results.csv")))


def num(s, digits=3):
    if s == "-":
        return "--"
    v = float(s)
    return "0" if v == 0 else f"{v:.{digits}e}"


def root_text(s):
    z = complex(s)
    if z.imag == 0:
        return f"{z.real:.12g}"
    return f"${z.real:.12g} {'+' if z.imag > 0 else '-'} {abs(z.imag):.4g}\\,i$"


with open("results_table.tex", "w") as fh:
    fh.write("\\begin{tabular}{@{}llllrlll@{}}\n\\toprule\n")
    fh.write("Problem & Method & Start & Root & Iter. & Final step & Residual & Status \\\\\n\\midrule\n")
    for r in rows:
        status = r["status"].replace("_", "\\_")
        fh.write(f"{r['problem']} & {NAMES[r['method']]} & {r['start']} & {root_text(r['root'])} & "
                 f"{r['iterations']} & {num(r['final_step'])} & {num(r['residual'])} & {status} \\\\\n")
    fh.write("\\bottomrule\n\\end{tabular}\n")

ref = {
    "P1": brentq(lambda x: x**3 - 7*x**2 + 20*x - 24, 1.5, 5, xtol=1e-15),
    "P2": brentq(lambda x: math.exp(-x) - 5*x, 0, 1, xtol=1e-15),
    "P3": 5.0,
    "P4": brentq(lambda x: math.atan(x - 2), -2, 8, xtol=1e-15),
}
cubic = np.roots([1, -7, 20, -24])

with open("verify_table.tex", "w") as fh:
    fh.write("\\begin{tabular}{@{}lllll@{}}\n\\toprule\n")
    fh.write("Problem & Method & Our root & Library root & $|$difference$|$ \\\\\n\\midrule\n")
    for r in rows:
        if r["status"] != "converged":
            continue
        z = complex(r["root"])
        if r["method"] == "muller_extra":
            lib = min(cubic, key=lambda w: abs(z - w))
            lib_text = f"${lib.real:.12g} - {abs(lib.imag):.12g}\\,i$"
            err = abs(z - lib)
        else:
            lib = ref[r["problem"]]
            lib_text = f"{lib:.15g}"
            err = abs(z - lib)
        fh.write(f"{r['problem']} & {NAMES[r['method']]} & {root_text(r['root'])} & {lib_text} & "
                 f"{err:.2e} \\\\\n")
    fh.write("\\bottomrule\n\\end{tabular}\n")
print("tables written")
