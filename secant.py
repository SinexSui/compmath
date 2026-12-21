import math

# ===== P1: f(x) = x^3 - 7x^2 + 20x - 24,  x0, x1 = a, b = 1.5, 5 =====
def f(x):
    return x**3 - 7*x**2 + 20*x - 24
x0, x1 = 1.5, 5

# ===== P2: f(x) = e^(-x) - 5x,  x0, x1 = a, b = 0, 1 =====
# def f(x):
#     return math.exp(-x) - 5*x
# x0, x1 = 0, 1

# ===== P3: f(x) = (x - 5)^3,  x0, x1 = a, b = 4, 6.5 =====
# def f(x):
#     return (x - 5)**3
# x0, x1 = 4, 6.5

# ===== P4: f(x) = arctan(x - 2),  x0, x1 = a, b = -2, 8 =====
# def f(x):
#     return math.atan(x - 2)
# x0, x1 = -2, 8


def secant(f, x0, x1, tol=1e-9, max_iter=200, steps=None):
    f0, f1 = f(x0), f(x1)
    step = None
    for i in range(1, max_iter + 1):
        if f1 == f0:
            return x1, i, step, "failed"
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if math.isnan(x2) or abs(x2) > 1e12:
            return x2, i, None, "diverged"
        step = abs(x2 - x1)
        if steps is not None:
            steps.append(step)
        if i <= 5:
            print(f"{i:3d}  x = {x2:.10f}  step = {step:.2e}")
        f2 = f(x2)
        if f2 == 0 or step < tol:
            return x2, i, step, "converged"
        x0, f0 = x1, f1
        x1, f1 = x2, f2
    return x1, max_iter, step, "max_iter"

if __name__ == "__main__":
    root, iters, step, status = secant(f, x0, x1)
    residual = abs(f(root)) if not math.isnan(root) else None
    print("root     =", root)
    print("iters    =", iters)
    print("step     =", step)
    print("residual =", residual)
    print("status   =", status)
