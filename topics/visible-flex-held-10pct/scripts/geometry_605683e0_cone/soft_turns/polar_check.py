"""Independently re-evaluate the regular polar Jacobi port in logarithmic radius."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from polar_shoulder import provider


def main():
    port,_=provider()
    modes=np.asarray(port["modes"],float)
    def rhs(t,y):
        z=np.exp(2*t)
        weight=15*(1-z)**2/(15-10*z+3*z*z)
        return modes**2*weight-y*y+(1-weight)*y
    estimated=[]
    for start in (-24.,-36.):
        res=solve_ivp(rhs,(start,0.),modes,method="DOP853",rtol=2e-13,atol=2e-14,max_step=.025)
        if not res.success:raise RuntimeError(res.message)
        estimated.append(res.y[:,-1]/port["cut"]["radius"])
    error=float(np.max(abs(estimated[-1]-port["linearSlope"])))
    if error>2e-7 or np.max(abs(estimated[1]-estimated[0]))>1e-9:
        raise ValueError("The independent smooth-pole Riccati calculation disagrees")
    print(json.dumps(dict(max_difference_from_8192_rk4=error,D2=float(estimated[-1][0]),D48=float(estimated[-1][-1]))))


if __name__=="__main__":main()
