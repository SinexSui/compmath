import cmath
import math

# For Muller use cmath (not math): iterates may be complex.

# ===== P1: f(x) = x^3 - 7x^2 + 20x - 24,  [a, b] = [1.5, 5],  extra start (4, 5, 6) =====
name = "P1"
def f(x):
    return x**3 - 7*x**2 + 20*x - 24
a, b = 1.5, 5
extra = (4, 5, 6)

# ===== P2: f(x) = e^(-x) - 5x,  [a, b] = [0, 1] =====
# name = "P2"
# def f(x):
#     return cmath.exp(-x) - 5*x
# a, b = 0, 1
# extra = None

# ===== P3: f(x) = (x - 5)^3,  [a, b] = [4, 6.5] =====
# name = "P3"
# def f(x):
#     return (x - 5)**3
# a, b = 4, 6.5
# extra = None

# ===== P4: f(x) = arctan(x - 2),  [a, b] = [-2, 8] =====
# name = "P4"
# def f(x):
#     return cmath.atan(x - 2)
# a, b = -2, 8
# extra = None


def muller(f, x0, x1, x2, tol=1e-9, max_iter=200, steps=None):
    x0, x1, x2 = complex(x0), complex(x1), complex(x2)
    f0, f1, f2 = f(x0), f(x1), f(x2)
    step = None
    for i in range(1, max_iter + 1):
        h1 = x1 - x0
        h2 = x2 - x1
        if h1 == 0 or h2 == 0 or h1 + h2 == 0:
            return x2, i, step, "failed"
        d1 = (f1 - f0) / h1
        d2 = (f2 - f1) / h2
        a = (d2 - d1) / (h2 + h1)
        b = a * h2 + d2
        c = f2
        disc = cmath.sqrt(b*b - 4*a*c)
        if abs(b + disc) > abs(b - disc):
            den = b + disc
        else:
            den = b - disc
        if den == 0:
            return x2, i, step, "failed"
        x3 = x2 - 2*c / den
        if math.isnan(abs(x3)) or abs(x3) > 1e12:
            return x3, i, None, "diverged"
        step = abs(x3 - x2)
        if steps is not None:
            steps.append(step)
        if i <= 5:
            print(f"{i:3d}  x = {x3:.10f}  step = {step:.2e}")
        f3 = f(x3)
        if f3 == 0 or step < tol:
            return x3, i, step, "converged"
        x0, f0 = x1, f1
        x1, f1 = x2, f2
        x2, f2 = x3, f3
    return x2, max_iter, step, "max_iter"

def run(x0, x1, x2):
    print(f"--- {name}: muller, start {x0}, {x1}, {x2} ---")
    root, iters, step, status = muller(f, x0, x1, x2)
    residual = abs(f(root)) if not math.isnan(abs(root)) else None
    print("root     =", root)
    print("iters    =", iters)
    print("step     =", step)
    print("residual =", residual)
    print("status   =", status)
    print()

if __name__ == "__main__":
    run(a, (a + b) / 2, b)   # standard run
    if extra is not None:
        run(*extra)          # extra run (P1 only)
