"""Quintic C2 blending and its first two derivatives in its own real coordinate."""
import numpy as np


def step(t):
    y=np.clip(t,0.,1.)
    return y**3*(10+y*(-15+6*y)),30*y**2*(1-y)**2,60*y*(1-y)*(1-2*y)
