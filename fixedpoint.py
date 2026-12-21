import math

# ===== P1: f(x) = x^3 - 7x^2 + 20x - 24,  g(x) = x - f(x)/5,  x0 = 4.2 =====
def f(x):
    return x**3 - 7*x**2 + 20*x - 24
def g(x):
    return x - f(x) / 5
x0 = 4.2

# ===== P2: f(x) = e^(-x) - 5x,  g(x) = e^(-x)/5,  x0 = 0.5 =====
# def f(x):
#     return math.exp(-x) - 5*x
# def g(x):
#     return math.exp(-x) / 5
# x0 = 0.5

# ===== P3: f(x) = (x - 5)^3,  g(x) = x - f(x),  x0 = 6.5 =====
# def f(x):
#     return (x - 5)**3
# def g(x):
#     return x - f(x)
# x0 = 6.5

# ===== P4: f(x) = arctan(x - 2),  g(x) = x - arctan(x - 2),  x0 = 0 =====
# def f(x):
#     return math.atan(x - 2)
# def g(x):
#     return x - math.atan(x - 2)
# x0 = 0


def fixed_point(f, g, x0, tol=1e-9, max_iter=200, steps=None):
    x = x0
    step = None
    for i in range(1, max_iter + 1):
        x_new = g(x)
        if math.isnan(x_new) or abs(x_new) > 1e12:
            return x_new, i, None, "diverged"
        step = abs(x_new - x)
        if steps is not None:
            steps.append(step)
        if i <= 5:
            print(f"{i:3d}  x = {x_new:.10f}  step = {step:.2e}")
        if f(x_new) == 0 or step < tol:
            return x_new, i, step, "converged"
        x = x_new
    return x, max_iter, step, "max_iter"

if __name__ == "__main__":
    root, iters, step, status = fixed_point(f, g, x0)
    residual = abs(f(root)) if not math.isnan(root) else None
    print("root     =", root)
    print("iters    =", iters)
    print("step     =", step)
    print("residual =", residual)
    print("status   =", status)
