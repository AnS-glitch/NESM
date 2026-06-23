import numpy as np
import random
steps = 10000

with open("rw100.dat", "w") as file:
	for iteration in range(100):
		position = 0				#Initial position
		for step in range(steps):
			p = np.random.rand(steps)
			if p[step] < 0.5:
				position = position - 1
			else:
				position = position + 1
		
		file.write(f"{iteration}	{position}\n")
	
