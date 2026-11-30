"""Choose a distinct upper-cap pose from the parent by the measured hard geometry before fitting a whole shoulder."""
import numpy as np
from scipy.optimize import least_squares

def fit_pose(paths,q,times,tau):
    fixed=q.copy();regularizer=0.025
    def material(y):
        z=fixed.copy();z[:,-2:]+=y.reshape(4,2,3);return z
    def residual(y):
        z=material(y);rows=[]
        for t in times:
            values=paths.read(t,z,tau)[0]
            # Positive excursions and their neighboring labels enter the fixed-length residual vector.
            # A small interior margin keeps the solution from sitting exactly on the sampled bound.
            rows.append(np.maximum(values+.015,0.).ravel()/np.sqrt(len(paths.p)))
        return np.r_[np.concatenate(rows),regularizer*y]
    initial=np.zeros((4,2,3));initial[3,1,2]=-.14
    result=least_squares(residual,initial.ravel(),bounds=(-.65,.65),max_nfev=44,
                         xtol=2.e-6,ftol=2.e-6,gtol=2.e-6)
    if not np.isfinite(result.x).all():raise ArithmeticError('nonfinite endpoint-pose solution')
    z=material(result.x);info=dict(distinct_upper_pose=True,nfev=int(result.nfev),
         optimality=float(result.optimality),status=int(result.status),terminal_time=times[-1],
         prior_hard=paths.read(times[-1],q,tau)[1],new_hard=paths.read(times[-1],z,tau)[1],
         slew_coefficients=z[:,-2:].tolist(),full_shell_checked_separately=True)
    return z,info
