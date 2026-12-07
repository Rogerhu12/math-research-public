"""Whole-waist angular correction with every original physical datum frozen.

The twenty base scalars are immutable.  Only the exterior angular shape is
unknown.  Its positive speed is omega + A*(nu_base-omega)*exp(sum e_j cos 2jq),
where A gives exactly a pi/2 quadrant turn.  The original cutoff and both
circular sectors are retained.  Neither the radial metric nor its positive
polar continuation reads e.  All inherited two-circle and one-pose rows are
evaluated.  This file describes a solver, not a proved closed surface.
"""
import argparse,gc,hashlib,json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
import macro_positive_pair as parent

OriginalFront=parent.Front
BASE=None
class FixedMetricFront(OriginalFront):
    def __init__(self,e,n):
        old=np.r_[BASE[:13],BASE[15:]]
        super().__init__(old,n)
        self.gctrl=BASE[10:15].copy()
        base_speed=self.speed
        modes=np.arange(1,len(e)+1)
        def weight(q):
            return (base_speed(q)-self.om)*np.exp(np.dot(e,np.cos(2*q*modes)))
        A=(1-self.om)*np.pi/(2*quad(weight,0.,self.b,points=[BASE[1]],epsabs=2e-14)[0])
        self.speed=lambda q:self.om+A*weight(q)
        cut=np.arccos(abs(np.cos(self.q)))
        gp=np.array([self.speed(u) for u in cut])
        self.waist_mean_sampling_error=float(gp.mean()-1)
        ph=self.q+self.d((gp-gp.mean())[:,None],-1)[:,0]
        eq=np.c_[-np.sin(ph),np.cos(ph),np.zeros(n)]
        es=np.tile([0.,0.,1.],(n,1))
        self.ini=np.column_stack([parent.R0/gp,np.zeros(n),
            parent.R0*self.d(eq,-1),es,eq,np.cross(es,eq)])
parent.Front=FixedMetricFront

def main(a):
    global BASE
    BASE=np.asarray(json.loads(a.base),dtype=float)
    if len(BASE)==18:BASE=np.r_[BASE[:13],0.,0.,BASE[13:]]
    if len(BASE)!=20:raise ValueError("freeze one complete eighteen/twenty-scalar base")
    frozen=BASE.copy()
    fingerprint=hashlib.sha256(BASE.astype('<f8').tobytes()).hexdigest()
    e=np.zeros(a.modes)
    if a.start:
        saved=np.load(a.start)
        if not np.array_equal(saved['base'],BASE):raise ValueError("whole base changed")
        old=saved['e']
        if len(old)>len(e):raise ValueError("do not truncate the existing angular field")
        e[:len(old)]=old
    if a.warp:
        e=np.asarray(json.loads(a.warp),dtype=float)
        if len(e)!=a.modes:raise ValueError("complete angular word length")
    if len(e)>a.nq//16:raise ValueError("angular sampling is insufficient for the added basis")
    scale=.10/np.sqrt(np.arange(1,len(e)+1))
    def ev(x,old=None,stress=False):
        try:
            if not np.array_equal(BASE,frozen):raise AssertionError("base mutated")
            return parent.evaluate(x,a.j,a.nr,a.nq,a.steps,old,stress)
        finally:
            parent.FreeMetric.atpoint.cache_clear()
            gc.collect()
    y,obs,state=ev(e,stress=a.audit);reg=a.reg
    for it in range(a.it+1):
        rec=dict(iter=it,cost=float(y@y),reg=float(reg),base=BASE.tolist(),
                 baseSHA256=fingerprint,warp=e.tolist(),**obs)
        print(json.dumps(rec),flush=True)
        if a.out:np.savez(a.out,base=BASE,e=e,val=state,obs=json.dumps(obs))
        if it==a.it:break
        cols=[]
        for k,s in enumerate(scale):
            z=np.zeros(len(e));z[k]=s*.0005
            yp,_,_=ev(e+z,state);ym,_,_=ev(e-z,state)
            cols.append((yp-ym)/.001)
        J=np.asarray(cols).T;H=J.T@J;G=J.T@y;accepted=False
        for trial in range(7):
            step=-np.linalg.solve(H+np.diag(.00003+reg*np.maximum(np.diag(H),.0006)),G)
            step/=max(1.,np.max(abs(step)))
            for t in [1.,.5,.22,.08,.03,.01]:
                cand=np.clip(e+t*scale*step,-2.,2.)
                try:yy,o,w=ev(cand,state)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                if yy@yy<y@y-1e-12 and o['gap']>.2*o['D0']+.004 and o['Cproduct']<10.12 and o['optical']>o['turnWindowHalf']+.001:
                    e,y,obs,state=cand,yy,o,w;reg=max(.0003,reg*.66);accepted=True;break
            if accepted:break
            reg*=4
        if not accepted:
            print(json.dumps(dict(noAcceptedPhysicalChange=True,iter=it,
                                  wholeBaseUnchanged=np.array_equal(BASE,frozen))),flush=True)
            break
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--base',required=True)
    p.add_argument('--modes',type=int,default=8);p.add_argument('--warp');p.add_argument('--start')
    p.add_argument('--j',type=int,default=7);p.add_argument('--nr',type=int,default=9)
    p.add_argument('--nq',type=int,default=256);p.add_argument('--steps',type=int,default=320)
    p.add_argument('--it',type=int,default=0);p.add_argument('--reg',type=float,default=.02)
    p.add_argument('--audit',action='store_true');p.add_argument('--out');main(p.parse_args())
