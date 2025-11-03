# uncomment the next line if running in a notebook
# %matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
import math
# mass, spring constant, initial position and velocity
GM = 6.42*6.67430* 10**3
r = np.array([10**3 , 0 , 0]) 
v = np.array([0 , math.sqrt(GM/10**3) , 0])

# simulation time, timestep and time
t_max = 20000
dt = 10
# 2 is the critical value, before that. Although the answer is not right, it is not instable
t_array = np.arange(0, t_max, dt)

# initialise empty lists to record trajectories
r_list = []
v_list = []

# Euler integration
for t in t_array:

    # append current state to trajectories
    r_list.append(r)
    v_list.append(v)

    # calculate new position and velocity
    r_value = (r[0]*r[0]+ r[1]*r[1]+r[2]*r[2])**0.5
    a = - GM * r_value**-3 *r
    r = r + dt * v
    v = v + dt * a

# convert trajectory lists into arrays, so they can be sliced (useful for Assignment 2)
r_array = np.array(r_list)
v_array = np.array(v_list)

#Verlet algorithm
# mass, spring constant, initial position and velocity
r = np.array([12**3 , 0 , 0]) 
v = np.array([0 , math.sqrt(GM/10**3) , 0])
pre_r = r - v*dt
r_value = (r[0]*r[0]+ r[1]*r[1]+r[2]*r[2])**0.5
a = - GM * r_value**-3 *r
aft_r  = 2*r-pre_r + a*dt**2 


r_v_list = []
v_v_list = []

for t in t_array:

    r_v_list.append(r)
    v_v_list.append(v)

    
    (r , pre_r) = (aft_r , r)
    r_value = (r[0]*r[0]+ r[1]*r[1]+r[2]*r[2])**0.5
    a = - GM * r_value**-3 *r
    aft_r  = 2*r - pre_r + a * dt**2
    v = (aft_r-pre_r)/(2*dt)

# convert trajectory lists into arrays, so they can be sliced (useful for Assignment 2)
r_v_array = np.array(r_v_list)
v_v_array = np.array(v_v_list)

# plot the p    osition-time graph
plt.figure(1)
plt.clf()
plt.xlabel('x (m)')
plt.grid()
plt.plot(r_v_array [:, 0], r_v_array [:, 1], label='y (m)')
plt.legend()
plt.show()
