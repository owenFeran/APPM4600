import numpy as np
for i in range(1,11):
    val=1-4*0.75*(np.sin(np.pi*i/(2*11)))**2
    print(val)