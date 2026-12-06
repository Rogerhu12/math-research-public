"""Same frozen waist sleeve at increasing angular, radial and Cartesian resolutions."""
import argparse,hashlib,importlib,json
from pathlib import Path
import numpy as np
from types import SimpleNamespace
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.special import comb
base=importlib.import_module('199e704e_normal_waist_sleeve')
def refine_inverse(r,j,n,gap):
    frame,_,b=original_oval(r,j,n,gap)
    x=2*np.pi*np.arange(256)/256;ix=np.arange(n+1)
    y=np.cos(x)**2
    rh=(comb(n,ix)*y[:,None]**ix*(1-y[:,None])**(n-ix))@b
    c=(np.fft.rfft(rh)/len(x)).real[:2*n+1]
    k=np.arange(1,len(c));coeff=2*c[1:]/c[0]
    def phase(q):
        q=np.asarray(q);t=q.copy()
        for _ in range(10):
            d=t+np.sin(t[...,None]*k)@(coeff/k)-q;rho=1+np.cos(t[...,None]*k)@coeff
            if rho.min()<=0:raise ValueError('angular parameter orientation')
            t-=d/rho
        return t
    print(json.dumps(dict(perimeter_error=float(c[0]-r),clock='finite-trigonometric Newton inversion')),flush=True)
    return frame,phase,b
original_oval=base.oval
def fixed(d):
    frozen={k:d[k].copy() for k in ('radius_knots','radius_accel','arc_start','arc_end','material_end','old_arc_end','stretch')}
    start=float(d['arc_start']);end=float(d['arc_end']);width=end-start;r=float(d['waist_perimeter_radius'])
    acc=BSpline(frozen['radius_knots'],frozen['radius_accel'],3);a=acc.antiderivative();b=a.antiderivative()
    def profile(s):
        t=np.clip((np.asarray(s)-start)/width,0.,1.);rad=r+width**2*(b(t)-b(0.)-a(0.)*t)
        return rad,-width*(a(t)-a(0.)),-acc(t)/rad
    def radial(metric,target,spans,jump,stretch):
        return r,end,profile,frozen
    return radial,np.unique(np.r_[0.,start+width*np.unique(acc.t),end])

def split_solver(boundaries,maximum):
    def integrate(rhs,span,y,t_eval,**kwargs):
        pts=np.asarray(t_eval);output=np.empty((len(y),len(pts)));output[:,0]=y
        for lo,hi in zip(boundaries[:-1],boundaries[1:]):
            indices=np.flatnonzero((pts>lo)&(pts<=hi))
            use=np.unique(np.r_[pts[indices],hi])
            state=solve_ivp(rhs,(lo,hi),y,t_eval=use,method='DOP853',rtol=7e-14,atol=2e-15,max_step=maximum)
            if not state.success:raise ArithmeticError(state.message)
            if len(indices):output[:,indices]=state.y[:,:len(indices)]
            y=state.y[:,-1]
        return SimpleNamespace(t=pts,y=output,message='Success over all fixed acceleration breaks')
    return integrate

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('metric',type=Path);p.add_argument('out',type=Path)
    for k,v in (('modes',64),('oval',24),('spans',40),('cartesian',768)):p.add_argument('--'+k,type=int,default=v)
    for k,v in (('gap',.52),('stretch',1.22),('end',.224),('step',.00055),('accel-jump',.80),('stop',8.)):p.add_argument('--'+k,type=float,default=v)
    p.add_argument('--stream',action='store_true');p.add_argument('--original-clock',action='store_true')
    p.add_argument('--frozen',type=Path,required=True);p.add_argument('--ode-step',type=float,default=.00065)
    a=p.parse_args()
    if hashlib.sha256(a.metric.read_bytes()).hexdigest()!="806062c05054b26a5e8a9776a671ba8a6bbf031e22f48398291f79b513548376":raise ValueError("parent meridional design")
    if hashlib.sha256(a.frozen.read_bytes()).hexdigest()!='44a35df529002c0a34c9662b9893a095805b4fb6cc726c55dc2dafe1dd8e5c55':raise ValueError('fixed physical parent')
    src=np.load(a.frozen,allow_pickle=False);radial,cuts=fixed(src)
    def checked_oval(*args):
        frame,inverse,b=(original_oval if a.original_clock else refine_inverse)(*args)
        if not np.array_equal(b,src['waist_rho_bernstein']):raise ValueError('changed waist input')
        return frame,inverse,b
    base.oval=checked_oval;base.radial=radial;base.solve_ivp=split_solver(cuts,a.ode_step)
    base.run(a)
