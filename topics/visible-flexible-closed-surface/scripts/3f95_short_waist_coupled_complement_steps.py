"""Use the complete Cartesian metric normal equations for a clamped R433 complement."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog

spec=importlib.util.spec_from_file_location("exchange",Path(__file__).with_name("3f95_short_waist_fixed_annulus_exchange.py"))
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
F=P.F

def metric_normal(grid,c,witness=False):
    g,V,U,err=grid.calc(c);S=grid.shape;n,m=S.shape
    H=np.zeros((S.size,S.size));rhs=np.zeros(S.size)
    for i in range(len(grid.q)):
        r=grid.rad[0][i];s=grid.rad[1][i]
        ids=np.flatnonzero(np.any((r!=0)|(s!=0),axis=1))
        r=r[ids];s=s[ids]
        a,b=grid.ang[0],grid.ang[1]/grid.f[i]
        def inner(x,z):return np.einsum('ui,uic->uc',x,z,optimize=True)[:,None,:]
        rows=np.stack((2*inner(V[i],a)*s,np.sqrt(2)*(inner(U[i],a)*s+inner(V[i],b)*r),2*inner(U[i],b)*r),axis=1)
        # sqrt(w) weights the same true linear map and its residual.
        weight=np.sqrt(1+15*(err[i]/max(err.max(),1e-15))**4)
        J=(rows*weight[:,None,None,None]).reshape(3*len(weight),-1)
        q=(g[i]*weight[:,None]).ravel()
        ix=(ids[:,None]*m+np.arange(m)).ravel()
        H[np.ix_(ix,ix)]+=J.T@J;rhs[ix]-=J.T@q
    if witness:
        d=np.cos(np.arange(S.size)).reshape(S.shape);d/=np.linalg.norm(d)
        eps=2e-7
        plus=grid.calc(c+eps*d)[0];minus=grid.calc(c-eps*d)[0]
        dy=(plus-minus)/(2*eps);w=1+15*(err/max(err.max(),1e-15))**4
        lhs=float(d.ravel()@H@d.ravel());direct=np.sum(w[...,None]*dy**2)
        if abs(lhs-direct)>2e-7*max(1,lhs):raise ValueError("true finite-difference Jacobian")
        print("whole metric Jacobian",abs(lhs-direct)/max(1,lhs),flush=True)
    return H,rhs

def directions(grids,c,cap):
    total=np.zeros((c.size,c.size));b=np.zeros(c.size);ns=0
    for i,g in enumerate(grids):
        H,y=metric_normal(g,c,i==0);total+=H;b+=y;ns+=g.nu*len(g.q)
        del H,y
    total/=ns;b/=ns
    C=P.Cost(grids[0]);m=c.shape[1];reg=np.zeros_like(total)
    for j,L in enumerate(C.fac):reg[j::m,j::m]=L@L.T/len(grids[0].q)
    curve=np.zeros_like(total);cb=np.zeros_like(b)
    for g in grids:
        J,rhs=g.curvature_contacts(c,c,cap-.04)
        if len(J):
            # Damp changes of near-active curvatures. Truly over-budget rows
            # drive a signed correction back to a small interior margin.
            w=np.clip((.04-rhs)/.04,0.,2.)
            Jr=w[:,None]*J
            curve+=Jr.T@Jr/max(1,len(J));cb+=Jr.T@(w*np.minimum(0,rhs+.038))/max(1,len(J))
    out=[]
    for mu,wall in ((.002,0),(.002,1),(.0002,.2),(.0002,4),(.02,4),(.02,.1)):
        h=total+mu*reg+wall*curve
        h.flat[::len(h)+1]+=1.e-12
        d=cho_solve(cho_factor(h,lower=True,check_finite=False),b+wall*cb,check_finite=False)
        out.append(d)
    return out

def solve(grids,c,trust,iterations,cap,count,compact=0):
    predicted=directions(grids,c,cap)
    cost=P.Cost(grids[0]);extras=[]
    for g in grids:
        J,h=P.gram_rows(g,c,c,count)
        ids=np.argsort(h)[-6:]
        extras.extend(cost.primal(x).ravel() for x in cost.dual(J[ids]))
        J,r=g.curvature_contacts(c,c,cap-.035)
        if len(J):extras.extend(cost.primal(x).ravel() for x in cost.dual(J[np.argsort(r)[:8]]))
    exact=np.stack(predicted+extras).T
    # Normalize in physical coefficient space. QR removes linear dependence
    # among the three samplings of the same geometric extrema.
    u,s,_=np.linalg.svd(exact/np.maximum(np.linalg.norm(exact,axis=0),1e-16),full_matrices=False)
    rays=u[:,s>s[0]*1.e-9]
    old=np.array([g.calc(c,True)[:2] for g in grids]);best=None;trial=c
    def price_ray(d,tag):
        nonlocal best
        for a in (1.,.8,.6,.4,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            z=c+a*d.reshape(c.shape);obs=np.array([g.calc(z,True)[:2] for g in grids])
            if np.all(obs[:,1]<cap) and np.all(obs[:,0]<old[:,0]):
                options=(float(obs[:,0].max()),a,z,obs)
                if best is None or options[0]<best[0]:best=options
                print("physical ray",tag,a,options[0],float(obs[:,1].max()),flush=True)
                break
    for j,d in enumerate(predicted):price_ray(d,"Gauss-Newton-"+str(j))
    rhs=[];As=[];n=rays.shape[1]
    # Cap the physical coefficient box directly; every prospective field is re-evaluated.
    bound=np.column_stack((rays,np.zeros(c.size)));As.extend((bound,-bound));rhs.append(np.full(2*c.size,trust))
    for i in range(iterations):
        for g in grids:
            J,v=P.gram_rows(g,c,trial,count)
            As.append(np.column_stack((J@rays,-np.ones(len(v)))));rhs.append(-v)
            K,v=g.curvature_contacts(c,trial,cap-.04)
            if len(K):
                As.append(np.column_stack((K@rays,np.zeros(len(K)))));rhs.append(v+.0394)
        sol=linprog(np.r_[np.zeros(n),1],A_ub=np.vstack(As),b_ub=np.concatenate(rhs),
                    bounds=[(None,None)]*n+[(0,None)],method="highs",options={"time_limit":25.,"threads":1})
        if not sol.success:print("physical LP",sol.message,flush=True);break
        d=rays@sol.x[:-1];price_ray(d,"priced-"+str(i));trial=c+d.reshape(c.shape)
    return best

if __name__=="__main__":
    P.subproblem=solve;P.main()
