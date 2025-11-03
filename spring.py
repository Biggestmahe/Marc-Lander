# uncomment the next line if running in a notebook
# %matplotlib inline
import numpy as np
import matplotlib.pyplot as plt

# mass, spring constant, initial position and velocity
m = 1
k = 1
x = 0.1
v = 1

# simulation time, timestep and time
t_max = 1000
dt = 1
# 2 is the critical value, before that. Although the answer is not right, it is not instable
t_array = np.arange(0, t_max, dt)

# initialise empty lists to record trajectories
x_list = []
v_list = []

# Euler integration
for t in t_array:

    # append current state to trajectories
    x_list.append(x)
    v_list.append(v)

    # calculate new position and velocity
    a = -k * x / m
    x = x + dt * v
    v = v + dt * a

# convert trajectory lists into arrays, so they can be sliced (useful for Assignment 2)
x_array = np.array(x_list)
v_array = np.array(v_list)



#Verlet algorithm
# mass, spring constant, initial position and velocity
m = 1
k = 1
x = 0
v = 1
pre_x = x - v*dt
a = -k*x/m
aft_x  = 2*x-pre_x + a*dt**2 

x_v_list = []
v_v_list = []

for t in t_array:

    x_v_list.append(x)
    v_v_list.append(v)

    
    (x , pre_x) = (aft_x , x)
    a = -k*x/m
    aft_x  = 2*x - pre_x + a * dt**2
    v = (aft_x-pre_x)/(2*dt)

# convert trajectory lists into arrays, so they can be sliced (useful for Assignment 2)
x_v_array = np.array(x_v_list)
v_v_array = np.array(v_v_list)


# plot the p    osition-time graph
plt.figure(1)
plt.clf()
plt.xlabel('time (s)')
plt.grid()
#plt.plot(t_array, x_array, label='x (m)')
#plt.plot(t_array, v_array, label='v (m/s)')
plt.plot(t_array, x_v_array, label='x_v (m)')
#plt.plot(t_array, v_v_array, label='v_v (m/s)')
plt.legend()
plt.show()
