"""Free the flat rim to the boundary with a zero-two-jet Cartesian spline at the fixed marked metric."""
import argparse
import importlib
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq

v=importlib.import_module('199e704e_normal_vector')


def rim_spline(modes,inner,levels=0):
    # The last free cubic has support up to the rim and is an exact multiple of (1-t)^3
    # on its last span. All three derivative traces through degree two vanish at the cap.
    cuts=1-inner*np.array([4.,3.4,2.8,2.4,2.,1.5,1.1,0.])
    if levels:
        cuts=np.sort(np.r_[cuts,1-inner*2.**-np.arange(1,levels+1)])
    basis=v.VectorSplines.__new__(v.VectorSplines)
    knots=np.r_[np.repeat(cuts[0],3),cuts,np.repeat(cuts[-1],3)]
    basis.spline=BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,extrapolate=False)
    basis.radials=basis.spline.c.shape[1];basis.cuts=cuts;basis.modes=modes;basis.size=3*basis.radials*modes
    basis.scale=np.ones(basis.radials*modes)
    return basis


def append_state(physical,filename):
    if filename is None:return physical
    with np.load(filename,allow_pickle=False) as s:
        if not (tuple(str(s[k]) for k in ('ancestor','material','metric','cap_metric'))==(v.NORMAL,v.AXIAL,v.METRIC,v.CAP) and s['ancestor_step']==.25):
            raise ValueError('wrong interior candidate ancestor')
        c=s['coefficients'];knots=s['knots'];modes=c.shape[-1]
    controls=np.zeros((len(knots)-4,3,modes));controls[3:-3]=c.transpose(1,0,2)
    spline=BSpline(knots,controls,3,extrapolate=False)
    def result(t,u):
        X,W=physical(t,u); inside=(t>=knots[3])&(t<=knots[-4]);tt=t[inside]
        for index,(a,b) in enumerate(v.ORDER):
            for axis in range(3):
                k=2*np.arange(modes)+(axis!=0);trig=np.sin if axis==1 else np.cos
                X[index,inside,:,axis]+=spline(tt,a)[:,axis]@(trig(u[:,None]*k+b*np.pi/2)*k**b).T
        return X,W
    return result


def correction(physical,t,u,basis,inner,axes=(1,2),levels=0,ridge_x=1e-4):
    X,W=physical(t,u);J=X[1:3].transpose(1,2,3,0)@W;E=J.swapaxes(-1,-2)@J-np.eye(2)
    i,j=np.indices(E.shape[:2]).reshape(2,-1);J=J[i,j];WI=W[i,j];R,A=basis.tables(t,u)
    # Displace by inner^3 to match the observed quadratic strain scale. Scaling cancels
    # in the least-squares fit. Only the final free radial control is used here.
    scale=inner**3;blocks=[]
    for axis in axes:
        dt=(R[1][i,-(1+levels):,None]*A[axis][0][j,None,:]).reshape(len(i),-1)*scale
        du=(R[0][i,-(1+levels):,None]*A[axis][1][j,None,:]).reshape(len(i),-1)*scale
        D=[dt*WI[:,0,h,None]+du*WI[:,1,h,None] for h in (0,1)]
        blocks.append(np.vstack([D[a]*J[:,axis,b,None]+D[b]*J[:,axis,a,None] for a,b in ((0,0),(0,1),(1,1))]))
    matrix=np.hstack(blocks);target=-np.concatenate([E[i,j,a,b] for a,b in ((0,0),(0,1),(1,1))]);unit=inner**2
    matrix/=unit;target/=unit
    # Small ridge controls weakly observed normal coefficients; no curvature theorem uses this objective.
    n=matrix.shape[1];rho=1e-4
    ridge=np.full(n,rho)
    if 0 in axes:ridge[:(1+levels)*basis.modes]=ridge_x
    coef,_,_,_=lstsq(np.vstack([matrix,np.diag(ridge)]),np.r_[target,np.zeros(n)],cond=1e-12)
    z=np.zeros((3,basis.radials,basis.modes));z[list(axes),-(1+levels):]=scale*coef.reshape(len(axes),1+levels,-1)
    return z.ravel()


def probe(physical,basis,t,u,z):
    return v.audit(physical,basis,t,u,[np.zeros_like(z),z])


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('directory',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--interior',type=Path);p.add_argument('--modes',type=int,default=24);p.add_argument('--width',type=float,default=.001);p.add_argument('--all-axes',action='store_true')
    p.add_argument('--ridge-x',type=float,default=1e-4)
    p.add_argument('--levels',type=int,default=0,choices=range(6))
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    _,_,base=v.restored_quarter(a.directory);physical=append_state(base,a.interior);basis=rim_spline(a.modes,a.width,a.levels)
    t=1-a.width*np.linspace(1,0,19+8*a.levels);u=np.linspace(0,np.pi/2,max(90,2*a.modes+1))
    z=correction(physical,t,u,basis,a.width,(0,1,2) if a.all_axes else (1,2),a.levels,a.ridge_x)
    witness=probe(physical,basis,np.array([.9991]),np.array([163*np.pi/512]),z)
    t=1-a.width*np.unique(np.r_[np.linspace(1,0,123),np.geomspace(1e-7,1,33)])[::-1]
    u=np.unique(np.r_[np.linspace(0,np.pi/2,317),163*np.pi/512]);core=probe(physical,basis,t,u,z)
    t=np.unique(np.r_[basis.cuts,np.linspace(basis.cuts[0],1,151)]);transition=probe(physical,basis,t,u,z)
    if core[1]['peak']>=core[0]['peak'] or witness[1]['peak']>=witness[0]['peak']:
        raise ArithmeticError('boundary release failed its actual metric test')
    state=a.output/'rim.npz';np.savez_compressed(state,coefficients=z.reshape(3,basis.radials,basis.modes),knots=basis.spline.t,
        ancestor=v.NORMAL,ancestor_step=.25,material=v.AXIAL,metric=v.METRIC,cap_metric=v.CAP,
        interior_state=v.digest(a.interior) if a.interior else '')
    v.report('rim_release',additive_state=v.digest(state),interior=v.digest(a.interior) if a.interior else None,
             witness=[a['peak'] for a in witness],end_collar=[a['peak'] for a in core],whole_support=[a['peak'] for a in transition],
             end_curvature=core[1]['curvature'],whole_support_curvature=transition[1]['curvature'],modes=basis.modes,width=a.width,levels=a.levels)


if __name__=='__main__':main()
