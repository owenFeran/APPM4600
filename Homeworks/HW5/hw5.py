import numpy as np


def evalF(xV): 
# vector function that you want to find the roots of

    F = np.zeros(2)
    x=xV[0]
    y=xV[1]
    F[0] = 3*x**2 - y**2
    F[1] = 3*x*y**2 - x**3 -1
 
    return F
    
def evalJ(xV): 
# Jacobian of the vector function you want to find the roots of
    x=xV[0]
    y=xV[1]
    J = np.array([[6*x,-2*y], 
        [3*y**2 -3*x**2,6*x*y]])

    return J


def Newton(x0,tol,Nmax):

    ''' inputs: x0 = initial guess, tol = tolerance, Nmax = max its'''
    ''' Outputs: xstar= approx root, ier = error message, its = num its'''

    for its in range(Nmax):
       J = evalJ(x0)
       Jinv = np.inv(J)
       F = evalF(x0)
       
       x1 = x0 - Jinv.dot(F)
       
       if (np.norm(x1-x0) < tol):
           xstar = x1
           ier =0
           return[xstar, ier, its]
           
       x0 = x1
    
    xstar = x1
    ier = 1
    return[xstar,ier,its]

def custom(x0,tol,nMax):

    J=evalJ(x0)
    Jinv=np.inv(J)
    f0=evalF(x0)
    x1=x0 - Jinv.dot(f0)

    for i in range(nMax):
        x1=x0 - Jinv.dot(f0)

        if np.norm(x1-x0)<tol:
            return x1

        x0=x1

    return x1
        




def main():
    x0=np.array([1,1])

    