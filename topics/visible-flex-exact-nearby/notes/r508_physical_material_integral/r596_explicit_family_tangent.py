"""Differentiate the explicit signed five-quintic family on the entire control interval."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from r596_full_physical_trial_load import design,actual_slopes_guard
from r596_selected_meridian_adjoint import digest

def run(root):
    head=json.loads(next(root.rglob('directional-head.json')).read_text())
    grid=np.asarray(head['grid']);h=np.diff(grid)
    if head['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203' or len(h)!=19601:
        raise ValueError('different signed meridian clock')
    y,p,q,par=design(root,grid,head['anchor'])
    ep,eq=actual_slopes_guard(grid,y,head['anchor'])
    s=F(float(2.171e-7))
    left=[0,1,-F(3,2)/s,2/s,-F(1,2)/s]
    right=[0,1,F(1,2)/s,-2/s,F(3,2)/s]
    states=[[1,-s,1,0,0],[1,0,-F(1,2),2,-F(1,2)],[1,s,0,0,1]]
    weight=np.asarray([left,right]+states,dtype=float).T
    n=3*np.arange(47)
    widths=np.array([0.,.0009,.00225,.005])
    # pointwise array axes: time cell, physical angular width, derivative.
    ids=[(0,0),(1,0),(0,1),(0,2),(1,1),(0,3),(1,2),(2,0)]
    prices=np.empty((len(h),len(widths),len(ids),2))
    for a in range(0,len(h),128):
        b=min(a+128,len(h));sl=slice(a,b);H=h[sl,None,None]
        v0=y[a:b];v1=y[a+1:b+1];d0=p[sl,0]*H/5;d1=p[sl,1]*H/5
        q0=q[sl,0]*H**2/20;q1=q[sl,1]*H**2/20
        ed0=ep[sl,0]*H/5;ed1=ep[sl,1]*H/5;eq0=eq[sl,0]*H**2/20;eq1=eq[sl,1]*H**2/20
        raw=np.stack([v0,v0+d0,v0+2*d0+q0,v1-2*d1+q1,v1-d1,v1],axis=1)
        base=(np.maximum(abs(v0),abs(v1))+2*(abs(d0)+abs(d1))+abs(q0)+abs(q1))*2e-14+1e-162
        er=np.stack([base,base+ed0,base+2*ed0+eq0,base+2*ed1+eq1,base+ed1,base],axis=1)
        z=raw@weight
        dz=(er@abs(weight)+2e-14*(abs(raw)@abs(weight))+1e-154)*(1+2e-12)
        bounds=[abs(z)+dz]
        for deg in (5,4):
            dr=np.diff(z,axis=1)
            rr=dz[:,1:]+dz[:,:-1]+2e-14*(abs(z[:,1:])+abs(z[:,:-1]))
            z=dr*deg/H[:,None]
            dz=(rr*deg/H[:,None]+2e-14*abs(z)+1e-152)*(1+2e-12)
            bounds.append(abs(z)+dz)
        for ib,R in enumerate(widths):
            # For either sine or cosine and physical |Im(theta)|<=R.
            envelope=np.cosh(n*R)*(1+2e-13)
            for k,(m,r) in enumerate(ids):
                e=np.einsum('krjc,j->krc',bounds[m],envelope*n**r)
                for which, col in enumerate((slice(0,2),slice(2,5))):
                    prices[sl,ib,k,which]=np.max(e[:,:,col],axis=(1,2))*(1+2e-12)+1e-147
    pars=[]
    for weights in [left,right]+states:
        pars.append([float(sum(F(float(par[j,k]))*w for j,w in enumerate(weights))) for k in range(2)])
    if not np.isfinite(prices).all():raise ArithmeticError('invalid directed jets')
    dst=root/'explicit-control-jet-rows.npz'
    np.savez_compressed(dst,grid=grid,widths=widths,orders=np.asarray(ids),upper=prices,
                        parameters=np.array(pars))
    compact=(grid[:-1]<7.11)&(grid[1:]>4.29)
    print('EXPLICIT_LOW_CONTROL_JETS',json.dumps(dict(coordinates=ids,widths=widths.tolist(),
          compact=prices[compact].max(axis=0).tolist(),allReal=prices[:,0].max(axis=0).tolist(),
          parameterEnds=pars,sha=digest(dst))))
if __name__=='__main__':run(Path(sys.argv[1]))
