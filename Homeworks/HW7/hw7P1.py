#p1
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 1 / (1 + (10*x)**2)

N = 17
#x_nodes = -1 + np.arange(N) * (2/N)
#chebyshev
inn=np.array([(2*i -1)*np.pi/(2*N) for i in range(N)])
x_nodes=np.cos(inn)
y_nodes = f(x_nodes)

# Columns correspond to descending powers of x
V = np.vander(x_nodes, N)
c = np.linalg.solve(V, y_nodes)

# 1001 evaluation points in [-1, 1)
x_plot = np.linspace(-1, 1, 1001, endpoint=False)

# np.polyval expects coefficients in descending-power order
p = np.polyval(c, x_plot)

plt.plot(x_plot, f(x_plot), label="f(x)")
plt.plot(x_plot, p, label="p(x)")
plt.plot(x_nodes, y_nodes, "o", label="data points")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()

print("Maximum |p(x)|:", np.max(np.abs(p)))