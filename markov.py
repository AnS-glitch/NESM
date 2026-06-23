import numpy as np

# Define the transition matrix
transition_matrix = np.array([
    [0.1, 0.6, 0.3],  # From state 0 to states 0 and 1
    [0.7, 0.1, 0.2],
    [0.1, 0.5, 0.4]   # From state 1 to states 0 and 1
])

# Define state names for reference
states = ['A', 'B', 'C']

# Initial state (0 corresponds to 'A', 1 corresponds to 'B',2 corresponds to 'C')
current_state = 2
count_A = 0
count_B = 0
count_C = 0
# Number of steps to simulate
num_steps = 100000

print("Starting state:", states[current_state])

# Simulate the Markov chain
for step in range(num_steps):
	current_state = np.random.choice([0, 1, 2], p=transition_matrix[current_state])
	if current_state==0:
        	count_A = count_A+1
	elif current_state==1:
		count_B = count_B+1
	elif current_state==2:
    		count_C = count_C+1
	#print(f"Step {step + 1}: {states[current_state]}")
	#print(p)
print(f"A = {count_A} B= {count_B} C={count_C}")


