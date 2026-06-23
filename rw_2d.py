import numpy as np
import random

steps = 1000

with open("rw2d.dat", "w") as file:
	for it in range(100):
		position = np.array([0,0])	#Initial position
		for step in range(steps):
			i = np.random.rand(steps)
			j = np.random.rand(steps)
			if i[step] < 0.5 and j[step] < 0.5:
				position = position - [1,1]
			elif i[step] < 0.5 and j[step] > 0.5:
				position = position + [-1,1]
			elif i[step] > 0.5 and j[step] < 0.5:
				position = position + [1,-1]
			else:
				position = position + [1,1]
		file.write(f"{position}\n")
			#print(f'position {position}')
		iteration = position
#print(f'position {position}')
