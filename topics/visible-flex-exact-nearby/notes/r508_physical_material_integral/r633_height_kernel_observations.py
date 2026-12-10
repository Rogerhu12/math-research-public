"""Reprice the seven unmodified nodal height fields with the original 33 positive derivative kernels."""
import numpy as np
from r633_original_material_moment_data import LD,UP,SM
from r633_wiener_radial_products import pulse_weights

def seven_height_data(m,shape):
    # Pair the original six known normal coefficients with their six original
    # moments, then append the seven true height errors. The normalized P5
    # averages of the unknown are sum_j (int K l_j') u(s_j)/h.
    mean,sup,km,kmi=m['nodeOnly']
    updated=dict(m,momentL2=np.concatenate([km,mean]),momentUniform=np.concatenate([kmi,sup]))
    mom,norm,ds=shape
    augmented=np.column_stack((mom,pulse_weights()/2))
    return updated,(augmented,norm,ds)
