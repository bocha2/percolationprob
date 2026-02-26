import numpy as np
from numpy.random import random as rng
import matplotlib.pyplot as plt

prob = 0.6
lattice_size = 10


repeat_number = 100
prob_list = np.arange(0.1,1,0.02)
for lattice_size in [5,10,15]:
   percolation_list = []
   for prob in prob_list:
       percolation = 0
       for repeat in range(repeat_number):
           n = np.zeros((lattice_size,lattice_size))
           occupancy = int(prob * (lattice_size-2) * (lattice_size-2))
           clust = np.zeros(lattice_size*lattice_size)
           d = np.zeros((lattice_size,lattice_size))
           x = 0
           for count in range(occupancy):
               i = int((lattice_size-2)*rng())+1
               j = int((lattice_size-2)*rng())+1
               while n[i,j] > 0:
                    i = int((lattice_size-2)*rng())+1
                    j = int((lattice_size-2)*rng())+1

               x = x+1
               n[i,j]=1
               d[i,j]=x
               clust[x]=x
                            
               if (n[i-1,j] !=0):
                    ind = d[i-1,j]
                    ind = clust[int(ind)]
                    while ind < 0:
                         ind = clust[int(-1*ind)]
                    if (ind !=x):
                         clust[int(ind)] = -1 * x
                    
                    
               if (n[i+1,j] != 0):
                   ind = d[i+1,j]
                   ind = clust[int(ind)]   
                   while ind < 0:
                       ind = clust[int(-1*ind)]      
                   if (ind !=x):
                       clust[int(ind)] = -1 * x

                    
               if (n[i,j-1] != 0):
                    ind = d[i,j-1]    
                    ind = clust[int(ind)]
                    while ind < 0:
                        ind = clust[int(-1*ind)]        
                    if (ind !=x):
                        clust[int(ind)] = -1 * x

                    
               if (n[i,j+1] != 0):
                    ind = d[i,j+1]    
                    ind = clust[int(ind)]
                    while ind < 0:
                        ind = clust[int(-1*ind)]
                    if (ind !=x):
                        clust[int(ind)] = -1 * x
                        
           for i in range(1, lattice_size -1):
                   for j in range(1, lattice_size - 1):
                    if d[i,j] > 0:
                           ind = d[i,j]
                           while clust[int(ind)] < 0:
                               ind = -clust[int(ind)]
                           d[i,j] = ind
                            
           bordertop = d[1,1:-1]
           borderdown = d[-2,1:-1]
           leftborder = d[1:-1,1]
           rightborder = d[1:-1,-2]

           common_cluster = set(bordertop) & set(borderdown) & set(leftborder) & set(rightborder)
           try :common_cluster.remove(0)
           except: pass
           if len(common_cluster) > 0:
               percolation = percolation + 1
       percolation_list.append(percolation/repeat_number)
   plt.plot(prob_list,percolation_list, label='Lattice Size = %d'%lattice_size)

plt.xlabel("Probability")
plt.ylabel("# of Percolated Lattices")
plt.legend()
plt.show()
