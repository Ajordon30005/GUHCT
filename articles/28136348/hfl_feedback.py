from hfl_core import FBit
import numpy as np

def apply_feedback(field, iterations=10, boundary=1.0):
    """
    Apply harmonic feedback to stabilize a field over multiple iterations.
    """
    for iteration in range(iterations):
        feedback = np.random.uniform(-0.01, 0.01, size=len(field))
        field = [f.stabilize(boundary) for f in (field + feedback)]
    return field
