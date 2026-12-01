"""A shared first, second and third polynomial spatial correction for the two antipodal legs."""
import numpy as np
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value


def system(ch,p,cfg,ix):
    C,B,R=ch;end=value(p,1.);a,dd,r,J=anchor(C,B,R,end,cfg,True)
    n=3*len(ix);H=np.zeros((n,n));g=np.zeros(n)
    if len(r):
        K=np.tile(J[:,ix],(1,3));H+=K.T@K;g-=K.T@r
    dD=dd[ix]
    for t in cfg['loads']:
        q=value(p,t)
        for side in (C,B):
            _,r,J,dr=physical(side,q,.1*a['D'],cfg,True)
            d=J[:,ix]
            K=np.column_stack([t**j*d+.1*dr[:,None]*dD for j in (1,2,3)])
            H+=K.T@K;g-=K.T@r
    return H,g

def step(H,g,ridge,trust):
    sc=np.maximum(np.sqrt(np.maximum(0.,np.diag(H))),.02)
    d=np.linalg.solve(H/sc[:,None]/sc[None,:]+ridge**2*np.eye(len(g)),g/sc)/sc
    return d*min(1.,trust/max(1e-14,float(np.max(abs(d)))))
