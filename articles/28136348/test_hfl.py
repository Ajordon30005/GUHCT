import numpy as np  # Ensure numpy is imported
from hfl_core import FBit
from hfl_sampling import harmonic_sampling
from hfl_feedback import apply_feedback
from hfl_simulation import multi_dimensional_simulation

# Initialize a state vector
state_vector = [FBit(np.random.uniform(0, 1)) for _ in range(5)]

# Test harmonic sampling
sampled_states = harmonic_sampling(state_vector, samples=100)
print(f"Sampled States: {sampled_states}")

# Test feedback stabilization
field = [FBit(0.1), FBit(0.5), FBit(0.9)]
stabilized_field = apply_feedback(field, iterations=10)
print(f"Stabilized Field: {stabilized_field}")

# Test multi-dimensional simulation
dimensions = 3
fields = multi_dimensional_simulation(dimensions, iterations=10)
for i, field in enumerate(fields):
    print(f"Field {i + 1}: {field}")
