"""Correct each actual time-node step with full continuous planar hard-source and opposite-center support rows."""
import numpy as np
from scipy.linalg import solve
from r938_complete_planar_end_segment_and_both_orders_of_shoulder_contact import inspect
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import time_basis
from r938_frozen_nondiagonal_metric_frames_and_global_curved_time_fit import fit

def proposal(grids,q,t,tau,trust,mode):
    if mode[0]>0:
        timed,diag=fit(grids,q,[t],tau,mode,trust/max(.2,np.linalg.norm(time_basis(t))))
        raw=np.tensordot(time_basis(t),timed,axes=1)
    else:
        raw=np.zeros(q.shape[1:]);diag=dict(kind='planar-disk support direction')
    rr=[];bb=[]
    for g in grids:
        _,r,b=inspect(g,q,t,tau,with_rows=True,count=28)
        rr.extend(r);bb.extend(b)
    d=raw.ravel();rad=trust
    if rr:
        A=np.asarray(rr).reshape(len(rr),-1);b=np.asarray(bb);idx=(b-A@d)>0
        A=A[idx];b=b[idx]
        if len(A):
            # Transform the trial itself, concentrating the correction on each violated support plane.
            # The least-norm row correction never asks a strictly feasible plane to be active.
            H=A@A.T;H.flat[::len(A)+1]+=.10
            d=d+A.T@solve(H,b-A@d,assume_a='pos')
        diag['active_panel_halfspaces']=int(len(A))
    d=d.reshape(raw.shape);factor=min(1.,rad/max(1.e-12,np.max(np.linalg.norm(d,axis=1))));d*=factor
    diag['final_instantaneous_limit']=float(factor)
    return d,diag
