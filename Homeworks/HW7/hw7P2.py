import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 1 / (1 + (10*x)**2)

N = 20
#x_nodes = -1 + np.arange(N) * (2/N)
inn=np.array([(2*i -1)*np.pi/(2*N) for i in range(N)])
x_nodes=np.cos(inn)
y_nodes = f(x_nodes)

def phi(N,x_nodes,x):
    prod=1
    for i in range(N):
        prod=prod* (x-x_nodes[i])

    return prod

def w(N,j,x_nodes):
    tot=1
    for i in range(N):
        if j!=i:
            tot=tot*(x_nodes[j]-x_nodes[i])

    return 1/tot

    return 1/tot
def polynomial(x,N,x_nodes,y_nodes):
    phi_val=phi(N,x_nodes,x)
    tot=0
    for j in range(N):
        w_val=w(N,j,x_nodes)
        f=y_nodes[j]
        tot+= (w_val*f)/(x-x_nodes[j])

    return phi_val*tot

x_plot = np.linspace(-1+1e-8, 1, 1001, endpoint=False)
#x_plot test
#x_plot=np.linspace(-0.1,0.1,1001)
plt.plot(x_plot, f(x_plot), label="f(x)")
plt.plot(x_plot, polynomial(x_plot,N,x_nodes,y_nodes), label="p(x)")
plt.plot(x_nodes, y_nodes, "o", label="data points")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
#plt.xlim(-0.1,0.1)
plt.show()