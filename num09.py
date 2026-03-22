import numpy as np
temps = np.array([20,32,45,15,50])
# filtered_temps = temps[temps>30]
# print(filtered_temps)
temps[temps<25]=0
print(temps)