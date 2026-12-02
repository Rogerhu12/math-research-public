"""Sparse constrained Gauss--Newton steps on the frozen complete shell."""
import argparse
import numpy as np
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import splu
from scipy.optimize import minimize
from monotone_closed import PARS,physical_spline
from monotone_fixed import FixedChart,Grid,digest,EXPECTED
from monotone_refine import raise_space,system


def constrained_direction(J,r,c,caprows,ctrl,spans,peak,ridge,pen):
    js=J[c<0]
    rv=-r[c<0]
    w=np.sqrt(.08+(np.abs(rv)/peak)**4)
    jw=js.multiply(w[:,None]).tocsr()
    n,m=ctrl.shape
    # Physical control second-differences on every harmonic. This is a local quadratic cost.
    diff=diags((np.ones(n-2),-2*np.ones(n-2),np.ones(n-2)),(0,1,2),shape=(n-2,n))
    dd=kron(diff,eye(m),format='csr')*(pen*spans**2)
    H=(jw.T@jw+dd.T@dd).tocsc()
    scale=np.sqrt(np.maximum(H.diagonal(),1e-9))
    H=H+diags((ridge*scale)**2,format='csc')
    factor=splu(H)
    z=factor.solve(-jw.T@(w*rv))
    # Eliminate a small set of signed curvature constraints through the positive definite normal system.
    C=J[c==0].tocsr()
    b=r[c==0]
    if len(b)==0:
        return z.reshape(ctrl.shape)
    active=np.empty(0,dtype=int)
    unconstrained=z.copy()
    for _ in range(5):
        bad=C@z-b
        if max(bad)<=1e-5:
            break
        take=np.argsort(bad)[-48:]
        take=take[bad[take]>1e-5]
        active=np.union1d(active,take)
        Ca=C[active]
        Z=factor.solve(Ca.toarray().T)
        S=np.asarray(Ca@Z)
        S=(S+S.T)/2
        gap=Ca@unconstrained-b[active]
        unit=np.sqrt(np.maximum(np.diag(S),1e-18))
        Sn=S/(unit[:,None]*unit[None,:])
        q=gap/unit
        def quadratic(x):
            a=Sn@x
            return .5*np.dot(x,a)-q@x,a-q
        nu=minimize(quadratic,np.zeros(len(q)),jac=True,method='L-BFGS-B',bounds=[(0,None)]*len(q),
                    options={'maxiter':900,'ftol':1e-14,'gtol':2e-9}).x
        z=unconstrained-Z@(nu/unit)
    return z.reshape(ctrl.shape)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True)
    p.add_argument('--spans',type=int,default=64)
    p.add_argument('--modes',type=int,default=8)
    p.add_argument('--iters',type=int,default=8)
    p.add_argument('--cap',type=float,default=7.36)
    p.add_argument('--output',required=True)
    a=p.parse_args()
    sp,_=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    chart=FixedChart(sp,768)
    radial,ctrl=raise_space(a.start,a.spans,a.modes)
    configs=[(89,47,.41,.23),(157,71,.317,.731),(113,61,.23,.591),(173,83,.693,.389)]
    grids=[Grid(chart,radial,a.spans,a.modes,*v) for v in configs]
    for it in range(a.iters+1):
        checks=[g.evaluate(ctrl) for g in grids]
        peak=max(z[0][0] for z in checks)
        cur=max(z[3] for z in checks)
        print('active step',it,'control',digest(ctrl),'peaks',[float(z[0][0]) for z in checks],
              'inner',max(z[2] for z in checks),'curvature',cur,flush=True)
        if it==a.iters:
            break
        J,r,c=system(grids,ctrl,a.cap)
        ok=False
        for ridge,pen in ((.006,.005),(.025,.02),(.002,.002),(.06,.05)):
            direction=constrained_direction(J,r,c,None,ctrl,a.spans,peak,ridge,pen)
            direction*=min(1.,.00085/max(np.max(abs(direction)),1e-30))
            for t in (1.,.5,.25,.125,.0625,.03125,.015625):
                new=ctrl+t*direction
                obs=[g.evaluate(new) for g in grids]
                e,k=max(z[0][0] for z in obs),max(z[3] for z in obs)
                if e<peak*(1-1e-6) and k<=max(a.cap+.02,cur-1e-5):
                    ctrl=new
                    print('accepted active regularization fraction',ridge,pen,t,flush=True)
                    ok=True
                    break
            if ok:
                break
        if not ok:
            print('no accepted active direction',flush=True)
            break
    np.savez(a.output,control=ctrl,knots=radial.t,modes=a.modes,source=EXPECTED)


if __name__=='__main__':
    main()
