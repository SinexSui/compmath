import math

# ===== P1: f(x) = x^3 - 7x^2 + 20x - 24,  [a, b] = [1.5, 5] =====
def f(x):
    return x**3 - 7*x**2 + 20*x - 24
a, b = 1.5, 5

# ===== P2: f(x) = e^(-x) - 5x,  [a, b] = [0, 1] =====
# def f(x):
#     return math.exp(-x) - 5 * x
# a, b = 0, 1

# ===== P3: f(x) = (x - 5)^3,  [a, b] = [4, 6.5] =====
# def f(x):
#     return math.pow(x - 5, 3)
# a, b = 4, 6.5

# ===== P4: f(x) = arctan(x - 2),  [a, b] = [-2, 8] =====
# def f(x):
#     return math.atan(x - 2)
# a, b = -2, 8


def false_position(f, a, b, tol=1e-9, max_iter=200, steps=None):
    fa, fb = f(a), f(b)
    if fa == 0:
        return a, 0, None, "converged"
    if fb == 0:
        return b, 0, None, "converged"
    if fa * fb > 0:
        return None, 0, None, "no_bracket"
    prev = None
    step = None
    for n in range(1, max_iter + 1):
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        if prev is not None:
            step = abs(c - prev)
            if steps is not None:
                steps.append(step)
        if n <= 5:
            print(f"{n:2d}  a={a:.6f}  b={b:.6f}  c={c:.6f}  f(c)={fc:+.6f}")
        if fc == 0 or (step is not None and step < tol):
            return c, n, step, "converged"
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
        prev = c
    return c, max_iter, step, "max_iter"

if __name__ == "__main__":
    root, n, step, status = false_position(f, a, b)
    print("root:", root)
    print("iterations:", n)
    print("final step:", step)
    print("residual:", abs(f(root)) if root is not None else None)
    print("status:", status)
