"""Recover the common physical curvature using bracketed inverses of the two monotone arclength splines."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq
import r938_move_the_two_closed_meridians_together_with_their_common_gauss_curvature_below_both_actual_bending_rates as problem


def monotone_rate(self,i,V,x,jac):
    sh=self.shape
    c=V[2+i*self.n:2+(i+1)*self.n]
    f=BSpline(sh.t,c,3);anti=f.antiderivative();baseline=anti(0.)
    th=self.work.theta[i]
    def arclength(y):return (1+self.d)*th*problem.curves.psi(y)+anti(y)-baseline
    def speed(y):return (1+self.d)*th*problem.curves.dpsi(y)+f(y)
    t=arclength(sh.breaks);goal=self.L*x
    if np.any(np.diff(t)<=0) or np.min(goal)<-4e-10 or np.max(goal)>t[-1]+4e-10:
        raise ArithmeticError('Physical material target outside the increasing spline: '+repr((i,float(t[-1]),self.L,float(np.max(goal)))))
    where=np.clip(np.searchsorted(t,goal,side='right')-1,0,len(t)-2)
    lo=sh.breaks[where].copy();hi=sh.breaks[where+1].copy()
    y=lo+(hi-lo)*np.clip((goal-t[where])/(t[where+1]-t[where]),0.,1.)
    # Every active interval shrinks by at least a factor 7/8; pure bisection follows the fast passes.
    for k in range(72):
        err=arclength(y)-goal;done=np.abs(err)<1.2e-13
        if np.all(done):break
        lo=np.where(~done&(err<0),y,lo);hi=np.where(~done&(err>0),y,hi)
        mid=(lo+hi)/2
        if k<13:
            new=y-err/speed(y);margin=(hi-lo)/8
            mid=np.where((new>lo+margin)&(new<hi-margin),new,mid)
        y=np.where(done,y,mid)
    for index in np.flatnonzero(abs(arclength(y)-goal)>3e-11):
        target=np.clip(goal[index],t[0],t[-1])
        y[index]=brentq(lambda z:arclength(z)-target,sh.breaks[where[index]],sh.breaks[where[index]+1],
             xtol=5e-15,rtol=2e-15)
    error=float(np.max(abs(arclength(y)-goal)))
    if error>4e-10:raise ArithmeticError('Residual on bracketed true arclength: '+str(error))
    a=th*problem.curves.dpsi(y);b=f(y);den=speed(y)
    if np.min(den)<=0:raise ArithmeticError('Nonpositive physical speed')
    n=a/den
    if not jac:return n,y,None
    dy=-sh.mass(y)/den[:,None]
    derivative=(((-3*th*y)*b-a*f.derivative()(y))[:,None]*dy-a[:,None]*sh.bas(y))/den[:,None]**2
    return n,y,derivative


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());root=Path(sys.argv[2])
    rec=cfg['input_objects']['partial'];p=root/rec['name'];data=p.read_bytes()
    if len(data)!=rec['bytes'] or hashlib.sha256(data).hexdigest()!=rec['sha256']:raise ValueError('Unregistered partial checkpoint')
    history=json.loads(data)
    sizes=[len(v.get('iterations',[])) for v in history.get('worlds',[])]
    print('RESTORED_PHYSICAL_ARCLENGTH_CHECKPOINT',json.dumps(dict(status=history['status'],error=history.get('error'),
         recorded_physical_iterations=sizes,previous_inner_ns=history['inner_ns'],source=rec)),flush=True)
    if any(sizes):raise ValueError('The failed run retained physical iterations requiring an explicit continuation')
    problem.JointClock.rate=monotone_rate
    problem.main()


if __name__=='__main__':main()
