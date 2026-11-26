from hfl_core import FBit
from hfl_feedback import apply_feedback
import numpy as np

def multi_dimensional_simulation(dimensions, iterations=10, boundary=1.0):
    """
    Simulate a multi-dimensional harmonic system.
    """
    fields = [np.array([FBit(np.random.uniform(0, 1)) for _ in range(dimensions)]) for _ in range(dimensions)]

    for iteration in range(iterations):
        for i, field in enumerate(fields):
            feedback = np.random.uniform(-0.01, 0.01, size=field.shape)
            fields[i] = np.array([f.stabilize(boundary) for f in (field + feedback)])

    return fields
