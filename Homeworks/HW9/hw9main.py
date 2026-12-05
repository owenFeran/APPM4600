import numpy as np
import matplotlib.pyplot as plt

p33=lambda x: np.sin(x)-(x-7/60 * x**3)/(1+ 1/20 * x**2)
p42=lambda x:np.sin(x)-(x-7/60 * x**3)/(1+ 1/20 * x**2)
p24=lambda x:np.sin(x)- (x)/(1+ 1/6 * x**2+7/360 * x**4)
maclaurin = lambda x:np.sin(x)- (x-x**3/6+x**5/120)
x=np.arange(0,5,0.05)
plt.plot(x,np.abs(maclaurin(x)),label='Maclaurin')
plt.plot(x,np.abs(p33(x)),label='P33')
plt.plot(x,np.abs(p42(x)),label='P42')
plt.plot(x,np.abs(p24(x)),label='P24')
plt.legend()
plt.show()