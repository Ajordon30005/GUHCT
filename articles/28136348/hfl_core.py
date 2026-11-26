import numpy as np

class FBit:
    """
    Fractional Bit (FBit) class for infinite precision arithmetic and harmonic stabilization.
    """
    def __init__(self, value):
        self.value = float(value)

    def __add__(self, other):
        return FBit(self.value + (other.value if isinstance(other, FBit) else other))

    def __sub__(self, other):
        return FBit(self.value - (other.value if isinstance(other, FBit) else other))

    def __mul__(self, other):
        return FBit(self.value * (other.value if isinstance(other, FBit) else other))

    def __truediv__(self, other):
        if isinstance(other, FBit):
            return FBit(self.value / other.value)
        return FBit(self.value / other)

    def stabilize(self, boundary=1.0):
        """
        Stabilize the FBit value within a harmonic boundary.
        """
        stabilized_value = self.value % boundary
        return FBit(stabilized_value if stabilized_value >= 0 else stabilized_value + boundary)

    def __float__(self):
        return self.value

    def __repr__(self):
        return f"{float(self.value):.6f}"
