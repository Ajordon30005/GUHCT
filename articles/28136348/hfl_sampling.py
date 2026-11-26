from hfl_core import FBit
import numpy as np

def harmonic_sampling(state_vector, samples=100):
    """
    Perform harmonic sampling on a state vector.
    """
    probabilities = [float(state.value ** 2) for state in state_vector]
    total_probability = sum(probabilities)
    probabilities = [p / total_probability for p in probabilities]
    
    sampled_indices = np.random.choice(len(state_vector), size=samples, p=probabilities)
    sampled_states = [state_vector[idx] for idx in sampled_indices]
    return sampled_states
