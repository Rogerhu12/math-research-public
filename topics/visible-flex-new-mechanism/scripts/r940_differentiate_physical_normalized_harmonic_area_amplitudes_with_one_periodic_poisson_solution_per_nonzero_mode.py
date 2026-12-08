"""Exact tangent cotangents of the magnitudes of normalized physical harmonic area modes."""
import numpy as np
import exact_periods as hp

def amplitude_rows(o,waves,loads=True):
    rho=o.density;area=rho.mean();result=[];rows=[]
    for k in np.asarray(waves,dtype=int):
        phase=np.exp(2j*np.pi*(o.U@k))
        m=np.mean(rho*phase)/area;val=abs(m);result.append(val)
        if not loads:continue
        if val<1e-9:raise ArithmeticError('zero mode amplitude needs a cone derivative')
        c=phase*np.conj(m)/val
        vj=(c.real-val)/area
        source=rho*np.real(2j*np.pi*c)/area
        # The two harmonic right hand sides are k_1 and k_2 times this same function.
        g=hp.gradient(o.solve(source),o.k,o.l)
        gd=g[...,None]*k
        A=gd@o.D.swapaxes(-1,-2);A=-.5*(A+A.swapaxes(-1,-2))
        S=.5*(rho*vj+np.sum(A*o.C,axis=(-1,-2)))[...,None,None]*o.inverse-rho[...,None,None]*(o.inverse@A@o.inverse)
        rows.append(S/rho.size)
    return np.asarray(result),np.asarray(rows)
