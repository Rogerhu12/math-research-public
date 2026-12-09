"""Optimize a weighted material RMS lower bound over all rigid motions and both signs."""
import json
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as parent


def compensated_rotation(angle):
    c,s=np.cos(angle),np.sin(angle)
    return np.array([[c,0.,-s],[0.,1.,0.],[s,0.,c]])


def align(X,Y,w):
    w=np.maximum(w,0.)
    if w.sum()<1.e-15:
        w=np.ones(len(w))
    w=w/w.sum()
    x=w@X
    y=w@Y
    u,_,vh=np.linalg.svd((X-x).T@(w[:,None]*(Y-y)))
    Q=u@vh
    b=y-x@Q
    err=np.sum((Y-X@Q-b)**2,axis=1)
    return float(w@err),err,Q,b


def exchange(X,Y,warm=None):
    if warm is None:
        selection=set(np.linspace(0,len(X)-1,64,dtype=int))
        selection.update(np.argmax(abs(X[:,0,None]-np.array([-1.5,1.5])),axis=0))
        ids=np.array(sorted(selection))
        w=np.ones(len(ids))/len(ids)
    else:
        ids,w=warm
    best=(0.,ids,w)
    for step in range(28):
        XX,YY=X[ids],Y[ids]
        def obj(v):
            e,d,_,_=align(XX,YY,v)
            return -e,-(d-e)/max(v.sum(),1.e-15)
        fit=minimize(obj,w,jac=True,method='SLSQP',bounds=[(0.,1.)]*len(w),
                     constraints=[dict(type='eq',fun=lambda v:v.sum()-1,
                                       jac=lambda v:np.ones(len(v)))],
                     options=dict(maxiter=200,ftol=2.e-13))
        w=np.maximum(0.,fit.x)
        w/=w.sum()
        val,_,Q,b=align(XX,YY,w)
        if val>=best[0]:best=(val,ids.copy(),w.copy())
        full=np.sum((Y-X@Q-b)**2,axis=1)
        gap=float(full.max()-val)
        if gap<1.e-8:break
        high=np.argpartition(full,-16)[-16:]
        alive=w>2.e-10
        nxt=np.union1d(ids[alive],high)
        if np.array_equal(nxt,ids):break
        old=dict(zip(ids,w))
        w=np.array([old.get(n,0.) for n in nxt])
        w/=w.sum()
        ids=nxt
    val,ids,w=best
    use=w>1.e-12
    ids,w=ids[use],w[use]
    w=w/w.sum()
    val,_,Q,b=align(X[ids],Y[ids],w)
    upper=np.linalg.norm(Y-X@Q-b,axis=1).max()
    return float(np.sqrt(val)),float(upper),ids,w


def main():
    config,pin,world,out=map(Path,sys.argv[1:])
    out.mkdir(exist_ok=True)
    par=json.loads(config.read_text())
    if hashlib.sha256(world.read_bytes()).hexdigest()!=par['world_sha']:
        raise ValueError('world parameters differ from the actual 32-step return')
    obj=np.load(world)
    ref=parent.FrozenProfile(pin,par['reference_parameters'])
    M=par['angles']
    r,t=ref.bank(par['radial'],M,par['shift'])
    z=parent.bending(ref,r,t,float(obj['turn']),float(obj['vertical_scale']))
    cs=parent.make_columns(ref,r,t,par['radial_spans'],par['angular_modes'])
    upper=(z+parent.delta(z,cs,obj['coefficients']))[:,0]
    sh,_,_,_=parent.shell(M)
    X=np.concatenate((upper,sh))
    D=parent.diameter(upper)
    best=0.
    for k in par['phase_offsets']:
        angle=2*np.pi*k/M
        up=np.roll(upper.reshape(-1,M,3),-k,axis=1).reshape(-1,3)@compensated_rotation(angle)
        Y=np.concatenate((up,sh))
        lo,hi,ids,w=exchange(X,Y)
        print('ALL_MARKED_RMS',k,angle,len(ids),lo,hi,D,lo/D,hi/D,flush=True)
        if lo>best:
            best=lo
            moving=ids<len(upper)
            rr=np.full(len(ids),np.nan);tt=rr.copy()
            rr[moving]=r[ids[moving]];tt[moving]=t[ids[moving]]
            np.savez_compressed(out/'full-phase-selected-material-marks-and-rigid-alignment.npz',
                                phase=angle,moving=moving,r=rr,t=tt,w=w,X=X[ids],Y=Y[ids],
                                estimate_diameter=D,witness=lo,finite_upper=hi)
    print('SELECTED_MATERIAL_MARKS',hashlib.sha256((out/'full-phase-selected-material-marks-and-rigid-alignment.npz').read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    main()
