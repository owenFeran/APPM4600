import numpy as np
from numpy.linalg import inv 
from numpy.linalg import norm 
import time

def main():
    # x01=np.array([-1.5,1.25])
    # res1=fixedpt(x01,100,10**(-4))
    # print(res1)
    # res2=newton(x01,100,10**(-4))
    # print("")
    # print(f"Newton: {res2}")

    # x0=np.array([0,0])
    # res1=newton(x0,100,10**(-8))
    # res2=LazyNewton(x0,100,10**(-8))
    # res3=SlackerNewton(x0,100,10**(-8))

    # Nmax=100
    # tol=10**(-8)
    # t = time.time()
    # for j in range(50):
    #     [xstar,ier,its] =  newton(x0,Nmax,tol)
    # elapsed = time.time()-t
    # print(xstar)
    # # print('Newton: the error message reads:',ier) 
    # print('Newton: took this many seconds:',elapsed/50)
    # print('Netwon: number of iterations is:',its)

    # t = time.time()
    # for j in range(50):
    #     [xstar,ier,its] =  LazyNewton(x0,Nmax,tol)
    # elapsed = time.time()-t
    # print(xstar)
    # # print('Newton: the error message reads:',ier) 
    # print('LazxyNewton: took this many seconds:',elapsed/50)
    # print('LaxyNetwon: number of iterations is:',its)

    # t = time.time()
    # for j in range(50):
    #     [xstar,ier,its] =  SlackerNewton(x0,Nmax,tol)
    # elapsed = time.time()-t
    # print(xstar)
    # # print('Newton: the error message reads:',ier) 
    # print('Slack Newton: took this many seconds:',elapsed/50)
    # print('Slack Netwon: number of iterations is:',its)



    # print(res1)
    # for i in range(1):
    #         print("")
    # print(res2)
    # for i in range(1):
    #         print("")
    # print(res3)
    # for i in range(1):
    #     print("")
    x0=np.array([0,0,0])
    tol=10**(-6)
    #print(newton(x0,100,tol))
    #print(SteepestDescent(x0,tol,100))

    t = time.time()
    for j in range(50):
        [xstar,ier,its] =  newton(x0,100,tol)
    elapsed = time.time()-t
    print(xstar)
    # print('Newton: the error message reads:',ier) 
    print('Newton: took this many seconds:',elapsed/50)
    print('Netwon: number of iterations is:',its)

    t = time.time()
    for j in range(50):
        [xstar,balh,ier,its] =  SteepestDescent(x0,tol,100)
    elapsed = time.time()-t
    print(xstar)
    # print('Newton: the error message reads:',ier) 
    print('Steepest: took this many seconds:',elapsed/50)
    print('Steepest: number of iterations is:',its)

    t = time.time()
    for j in range(50):
        [xstar,balh,ier,its] =  newtonSteep(x0,tol,100)
    elapsed = time.time()-t
    print(xstar)
    # print('Newton: the error message reads:',ier) 
    print('Steepest Newton: took this many seconds:',elapsed/50)
    print('Steepest Newton: number of iterations is:',its)


def evalF(x):
    eq1= x[0]+np.cos(x[0]*x[1]*x[2])-1
    eq2= (1-x[0])**0.25 +x[1] +0.05*x[2]**2 -0.15*x[2]-1
    eq3=-x[0]**2 -0.1*x[1]**2+0.01*x[1]+x[2]-1
    return np.array([eq1,eq2,eq3])

def evalJ(x):
     y=x[1]
     z=x[2]
     x=x[0]
     return np.array(([1-np.sin(x*y*z)*y*z, -np.sin(x*y*z)*x*z, -np.sin(x*y*z)*x*y],[-0.25*(1-x)**(-0.75), 1,0.1*z-0.15],[2*x, -0.2*y + 0.01,1]))


def fixedpt(x0,nMax,tol):
    A=np.array(([0.016, -0.17],[0.52,-0.26]))
    x1=x0- A @ evalF(x0)
    res=[]
    res.append(x0)
    res.append(x1)
    if abs(np.linalg.norm(x1-x0))<tol:
        return res
    for i in range(nMax):
        x0=x1
        x1=x0 - A @ evalF(x0)
        res.append(x1)
        if abs(np.linalg.norm(x1-x0))<tol:
                return res

    print("max number")
    return res

def newton(x0,nMax,tol):
    J=evalJ(x0)
    jinv=np.linalg.inv(J)
    res=[]
    res.append(x0)
    x1=x0- jinv@ evalF(x0)
    res.append(x1)
    if abs(np.linalg.norm(x1-x0))<tol:
        return [x1,1,len(res)]
    for i in range(nMax):
        x0=x1
        x1=x0 - jinv @ evalF(x0)
        res.append(x1)
        if abs(np.linalg.norm(x1-x0))<tol:
            return [x1,0,len(res)]

    print("max number")

    return [x1,1,len(res)]

def LazyNewton(x0,Nmax,tol):

    ''' Lazy Newton = use only the inverse of the Jacobian for initial guess'''
    ''' inputs: x0 = initial guess, tol = tolerance, Nmax = max its'''
    ''' Outputs: xstar= approx root, ier = error message, its = num its'''

    J = evalJ(x0)
    Jinv = inv(J)
    for its in range(Nmax):

       F = evalF(x0)
       x1 = x0 - Jinv.dot(F)


       
       if (norm(x1-x0) < tol):
           xstar = x1
           ier =0
           return[xstar, ier,its]
           
       x0 = x1
    
    xstar = x1
    ier = 1
    return[xstar,ier,its]   

def SlackerNewton(x0,Nmax,tol):

    ''' Lazy Newton = use only the inverse of the Jacobian for initial guess'''
    ''' inputs: x0 = initial guess, tol = tolerance, Nmax = max its'''
    ''' Outputs: xstar= approx root, ier = error message, its = num its'''

    J = evalJ(x0)
    Jinv = inv(J)
    for its in range(Nmax):

       F = evalF(x0)
       if norm(Jinv.dot(F))< 10**(-6):
            J = evalJ(x0)
            Jinv = inv(J)
       
       x1 = x0 - Jinv.dot(F)


       
       if (norm(x1-x0) < tol):
           xstar = x1
           ier =0
           return[xstar, ier,its]
           
       x0 = x1
    
    xstar = x1
    ier = 1
    return[xstar,ier,its]   


def evalg(x):
# The least squares function you are minimizing

    F = evalF(x)
    g = F[0]**2 + F[1]**2 + F[2]**2
    return g

def eval_gradg(x):
# Grad g
    F = evalF(x)
    J = evalJ(x)
    
    gradg = np.transpose(J).dot(F)
    return gradg


###############################
### steepest descent code

def SteepestDescent(x,tol,Nmax):
    
    for its in range(Nmax):
        g1 = evalg(x)
        z = eval_gradg(x)
        z0 = norm(z)

        if z0 == 0:
            print("zero gradient")
        z = z/z0
        alpha1 = 0
        alpha3 = 1
        dif_vec = x - alpha3*z
        g3 = evalg(dif_vec)

        while g3>=g1:
            alpha3 = alpha3/2
            dif_vec = x - alpha3*z
            g3 = evalg(dif_vec)
            
        if alpha3<tol:
            print("no likely improvement")
            ier = 0
            return [x,g1,ier,its]
        
        alpha2 = alpha3/2
        dif_vec = x - alpha2*z
        g2 = evalg(dif_vec)

        h1 = (g2 - g1)/alpha2
        h2 = (g3-g2)/(alpha3-alpha2)
        h3 = (h2-h1)/alpha3

        alpha0 = 0.5*(alpha2 - h1/h3)
        dif_vec = x - alpha0*z
        g0 = evalg(dif_vec)

        if g0<=g3:
            alpha = alpha0
            gval = g0

        else:
            alpha = alpha3
            gval =g3

        x = x - alpha*z

        if abs(gval - g1)<tol:
            ier = 0
            return [x,gval,ier,its]

    print('max iterations exceeded')    
    ier = 1        
    return [x,g1,ier,its]

def newtonSteep(x0,tol,Nmax):
    newtonIt=newton(x0,Nmax,10**-2)
    newtonItCOunt=newtonIt[2]
    res=SteepestDescent(newtonIt[0],tol,Nmax)
    res[3]=res[3]+newtonItCOunt
    return res

     
main()