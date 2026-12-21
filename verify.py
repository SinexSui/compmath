"""Checks our roots in results.csv against library solvers (used only for verification):
scipy.optimize.brentq for real roots, numpy.roots for the cubic's complex roots."""

import csv
import math

import numpy as np
from scipy.optimize import brentq

reference = {
    "P1": brentq(lambda x: x**3 - 7*x**2 + 20*x - 24, 1.5, 5, xtol=1e-15),
    "P2": brentq(lambda x: math.exp(-x) - 5*x, 0, 1, xtol=1e-15),
    "P3": 5.0,                                        # exact triple root (x - 5)^3
    "P4": brentq(lambda x: math.atan(x - 2), -2, 8, xtol=1e-15),
}
cubic_roots = np.roots([1, -7, 20, -24])
print("numpy.roots for P1:", cubic_roots)

print(f"\n{'problem':<8}{'method':<16}{'status':<11}{'|our root - library root|':>26}")
with open("results.csv") as fh:
    for r in csv.DictReader(fh):
        if r["status"] != "converged":
            print(f"{r['problem']:<8}{r['method']:<16}{r['status']:<11}{'-':>26}")
            continue
        ours = complex(r["root"])
        if r["method"] == "muller_extra":             # complex root: nearest numpy root
            err = min(abs(ours - z) for z in cubic_roots)
        else:
            err = abs(ours - reference[r["problem"]])
        print(f"{r['problem']:<8}{r['method']:<16}{r['status']:<11}{err:>26.2e}")
