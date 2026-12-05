
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import BarycentricInterpolator, KroghInterpolator, CubicSpline

def f(x):
    return 1 / (1 + x**2)

def df(x):
    return -2*x / (1 + x**2)**2

x_plot = np.linspace(-5, 5, 10001)

for n in [5, 10, 15, 20]:

    # Chebyshev nodes
    x = 5 * np.cos(np.arange(n+1) * np.pi / n)
    x = np.sort(x)
    y = f(x)

    # Lagrange interpolation
    lagrange = BarycentricInterpolator(x, y)

    # Hermite interpolation
    x_h = np.repeat(x, 2)
    y_h = np.zeros(2*(n+1))
    y_h[0::2] = y
    y_h[1::2] = df(x)
    hermite = KroghInterpolator(x_h, y_h)

    # Natural cubic spline
    natural = CubicSpline(x, y, bc_type="natural")

    # Clamped cubic spline
    clamped = CubicSpline(
        x, y,
        bc_type=((1, df(-5)), (1, df(5)))
    )

    # Calculate errors
    e1 = max(abs(f(x_plot) - lagrange(x_plot)))
    e2 = max(abs(f(x_plot) - hermite(x_plot)))
    e3 = max(abs(f(x_plot) - natural(x_plot)))
    e4 = max(abs(f(x_plot) - clamped(x_plot)))

    print("n =", n)
    print("Lagrange error:", e1)
    print("Hermite error:", e2)
    print("Natural spline error:", e3)
    print("Clamped spline error:", e4)
    print()

    # Plot
    plt.figure(figsize=(9, 5))

    plt.plot(x_plot, f(x_plot), "k--", label="Actual")
    plt.plot(x_plot, lagrange(x_plot), label="Lagrange")
    plt.plot(x_plot, hermite(x_plot), label="Hermite")
    plt.plot(x_plot, natural(x_plot), label="Natural spline")
    plt.plot(x_plot, clamped(x_plot), label="Clamped spline")

    plt.title("Chebyshev nodes, n = " + str(n))
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.ylim(-0.5, 1.5)
    plt.legend()
    plt.grid()
    plt.show()
