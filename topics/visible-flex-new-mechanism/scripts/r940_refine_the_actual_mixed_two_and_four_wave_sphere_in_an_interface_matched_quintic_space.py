"""Restore the previous mixed Cartesian two-jets, admit their true interface differentiability, and refine at fixed metric."""
import os,json
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
import double as d

OUT=d.OUT
LEVS=[([10,12,11,18,9],8),([14,17,16,25,14],10),([18,22,20,31,18],12)]


class Medium(d.Model):
    def __init__(self,blocks,nm):
        super().__init__(blocks,nm)
        knot=np.r_[np.zeros(6),np.concatenate([np.r_[np.linspace(a,b,k+1)[1:-1],
                         np.repeat(b,4 if ix<4 else 0)]
                         for ix,(a,b,k) in enumerate(zip(d.EDGE[:-1],d.EDGE[1:],blocks))]),
                         np.full(6,d.S)]
        self.spline=BSpline(knot,np.eye(len(knot)-6)[:,1:],5,axis=0)
        self.nbvar=len(knot)-8
        self.size=self.nm*self.nbvar
        self.bounds=np.unique(knot)
        self.pivot=None


def physical_seed(m,raw):
    # Read the actual longitude of the saved normals. This does not assume that
    # two distinct spline bases eliminated the same radial coefficient.
    s=raw['s'];u=raw['u'];N=raw['canonical_normal'];x=raw['controls']
    d.ANGLES=x[-2:].copy()
    v=np.arctan2(N[1:,:,1],N[1:,:,0])
    b=np.angle(np.exp(1j*(u[None,:]-v)))
    eta=d.envelope(s[1:],0.)[0]
    y=b-eta[:,None]*d.ob.pole_angle(v,x[-3])[0]
    waves=np.sin(v[:,:,None]*m.n)
    coef=np.stack([np.linalg.lstsq(A,q,rcond=None)[0] for A,q in zip(waves,y)])
    c=np.linalg.lstsq(m.matrices(s[1:],0.)[0],coef,rcond=None)[0].T
    return np.r_[c.ravel(),x[-3:]]


def solve(r,x,static=False):
    lo=np.r_[np.full(r.m.size,-np.inf),-.95,.34,1.10]
    hi=np.r_[np.full(r.m.size,np.inf),.95,2.32,2.45]
    if static:
        ang=x[-2:].copy()
        unpack=lambda z:np.r_[z,ang]
        # The old two requested amplitudes remain fixed alongside the previous
        # exact static metric. This comparison is deliberately overdetermined.
        sol=least_squares(lambda z:r.calc(unpack(z)),x[:-2],jac=lambda z:r.J(unpack(z))[:,:-2],
                          bounds=(lo[:-2],hi[:-2]),x_scale='jac',max_nfev=32,
                          ftol=2e-13,gtol=2e-12,xtol=2e-13)
        return unpack(sol.x),sol
    sol=least_squares(r.calc,np.clip(x,lo+1e-9,hi-1e-9),jac=r.J,bounds=(lo,hi),x_scale='jac',
                      max_nfev=38,ftol=3e-13,gtol=3e-12,xtol=3e-13)
    return sol.x,sol


def main():
    shape=os.environ['DOUBLE_SHAPE']
    A0=.006 if shape=='short' else .002
    m=Medium(*LEVS[0]);lev=0
    with np.load(os.environ['SAVED_TWO_JETS']) as raw:
        x=physical_seed(m,raw)
    rows=[];controls={}
    def rec(z,x,m):
        controls[z['case']]=x;controls[z['case']+'-basis']=np.array(m.blocks+[m.nm])
        rows.append(z)
        np.savez_compressed(OUT/'all-smooth-closure-states.npz',**controls)
        (OUT/'smooth-closure.json').write_text(json.dumps(rows,indent=2))
        print('SMOOTH_CLOSURE '+json.dumps(z),flush=True)
    goal=lambda A:np.array([A,.17*A])
    x,sol=solve(d.Residual(m,goal(A0)),x,True)
    z=d.physical(m,x,'fixed-static-meridian-and-two-targets',hold=True,keep=True)
    z.update(goal=A0,cost=float(sol.cost),nfev=sol.nfev);rec(z,x,m)
    cur=x.copy();prev=None;last=A0
    for A in [A0]+[v for v in [.006,.012,.020,.032,.047,.065,.087,.112,.145,.185,.23,.285,.35,.425,.50,.59,.67] if v>A0]:
        pred=cur.copy() if prev is None else cur+(cur-prev)*min(2,(A-last)/(last-before))
        while True:
            x,sol=solve(d.Residual(m,goal(A)),pred)
            name='quintic-A%03d-L%d'%(round(A*1000),lev)
            row=d.physical(m,x,name)
            row.update(goal=A,cost=float(sol.cost),nfev=sol.nfev)
            rec(row,x,m)
            if row['G']>.65e-6 or row['focal']>9.88 or A in [A0,.020,.065,.145,.285,.50]:
                check=d.physical(m,x,name+'-held',hold=True,keep=True);rec(check,x,m)
            else:check=row
            if check['G']<.98e-6:break
            if lev+1==len(LEVS):
                print('FINAL held whole metric',flush=True);return
            lev+=1;nex=Medium(*LEVS[lev])
            pred=d.transfer(m,x,nex);cur=d.transfer(m,cur,nex)
            if prev is not None:prev=d.transfer(m,prev,nex)
            m=nex
        if check['focal']>=10:
            print('FINAL held physical focal condition',flush=True);return
        if A==A0:cur=x
        else:before=last;last=A;prev,cur=cur,x
    print('QUINTIC_DONE',flush=True)


if __name__=='__main__':main()
