#usr/bin/env python

"""
This program will take in a file containing initial conditions
in order to predict the tempterature as a function of time.
The theoretical results will then be compared to the 
experimental results.

Patrick McDougall
9/26/12
"""

#importing libraries
from pylab import *
from sys import argv
from mpl_toolkits.mplot3d import axes3d, Axes3D
from scipy import interpolate as intp
from numpy import arange

#defining input and output files
ifilename = argv[1]
outputName = argv[2]

file2name = argv[2] + "_new_grid.txt"

#reading the file
ifile = open(ifilename,'r')
nums = ifile.readlines()
ifile.close()

N = len(nums)
#defining physical constant
rho_al = 2.7 #g/cm^3
k_al = 2.05 #W/cm*K
cp_al = .9 #J/g*K
dx = 2.95 #cm
dxN = dx/N
dx2 = dxN**2

alpha_al = k_al/(cp_al*rho_al)

tFom = dx2/alpha_al #this is out time step divided by
		# the forier number we will choose 
		# To get out time step we can
		#simply multiply by our forier number

#create an initial grid for the experimental data
#this will be used to create our simulation grid
exper_grid = zeros([N,N])

for i in range(len(nums)):
	
	cur = nums[i].split(' ')

	temp = []

	for j in range(len(cur)):

		try: 
	
			exper_grid[i,j] = cur[j]

		except:

			pass

#create a simulation grid in order to 
#decrease our delta x
NN = N*N
new_grid = zeros([NN,NN])

#setup to translate experimental grid to simulation grid
x = arange(0,10,1)
x = x*10 + 5
y = x

new_vals = intp.interp2d(x,y,exper_grid,kind='cubic')

#getting the simulation grid
for i in range(NN):

	for j in range(NN):

		sim_grid[i,j] = new_vals(j,i)



#starts writing our data file
#with the initial conditions of the system
#this file will have the information for
#each run in it when the program is finished
ofileName = outputName + "_sim.txt"

ofile = open(ofileName,'w')

Fom = 1/(515.7820)

time_step = tFom*Fom

print "The time step for each picture is: " + str(time_step) + "seconds"

#create a list of time values in order 
#to keep track of the time step 
#for each itteration
time = arange(0,120,time_step)

itt_number = 0

print_time = arange(0,120,2)

#define second grid for simulation
Temp_new = zeros([NN,NN])

#define plot range
minT = sim_grid.min()
maxT = sim_grid.max()
#for i in range(NN):

#	for j in range(NN):

#		Temp_new[i,j] = minT

#define name for saved pictures
for t in range(len(time)):

	filename = outputName + "%04d.txt" %itt_number

#now we are looking at how the temperature changes for each cell.

	#this will check to see if the time for the simulation
	#corresponds to the time that the experiment will read
	#these are the only files we want
	for p in print_time:

		if( time[t] > p - time_step/2. and time[t] < p + time_step/2. ):

			for i in range(N):

				for j in range(N):

					exper_grid[i,j] = sim_grid[i*N + N/2,j*N + N/2]

					ofile.write("%1.2f " %(exper_grid[i,j]))
	
				ofile.write("\n")

			ofile.write("\n")
			figname = argv[2] + "_" + '%04d' %(time[t]) + ".png"
			contourf(exper_grid,linspace(minT,maxT,N))
			colorbar()
			savefig(figname)
			clf()

			print "Picture " + figname + " saved"

	#takes into account the adiabatic condition for the boundary 
	for i in range(NN):

		for j in range(NN):

			if i == 99 and j == 99:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i-1,j] + sim_grid[i,j-1] + 2*sim_grid[i,j])

			elif i == 99:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i,j] + sim_grid[i-1,j] + sim_grid[i,j+1] + sim_grid[i,j-1])
				
			elif j == 99:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i+1,j] + sim_grid[i-1,j] + sim_grid[i,j] + sim_grid[i,j-1])
				
			elif i == 0:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i+1,j] + sim_grid[i,j] + sim_grid[i,j+1] + sim_grid[i,j-1])

			elif j == 0:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i+1,j] + sim_grid[i-1,j] + sim_grid[i,j+1] + sim_grid[i,j])
	
			elif j == 0 and i == 0:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i+1,j] + sim_grid[i,j+1] + 2*sim_grid[i,j])
		
			elif i == 0 and j == 99:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i+1,j] + sim_grid[i,j-1] + 2*sim_grid[i,j])

			elif i == 99 and j == 0:


				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i-1,j] + sim_grid[i,j+1] + 2*sim_grid[i,j])
			else:

				Temp_new[i,j] = (1 - 4*Fom)*sim_grid[i,j] + Fom*(sim_grid[i+1,j] + sim_grid[i-1,j] + sim_grid[i,j+1] + sim_grid[i,j-1])

	#copy the grid, rinse and repeat
	sim_grid = copy(Temp_new)
	itt_number += 1

ofile.close()
