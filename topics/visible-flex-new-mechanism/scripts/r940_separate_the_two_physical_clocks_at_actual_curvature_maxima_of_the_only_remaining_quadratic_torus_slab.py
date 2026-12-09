"""Independently integrate the true areas at candidate focal maxima of the actual second slab and localize the clock which governs the residual."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
from conformal_weight_covariance import integrate
from covariance_slab_verdict import centers
from actual_focal_samples import sample,box_value,param_numeric,SH
from conformal_weighted_area import b_slab,DEN
from verify_selected_anisotropic_world import actual_selected
from affine_conformal_rows import Basis,points
from constant_area_parallel_repair import report

def curvature(W,b):
    T=W[:,1:3];G=T@T.swapaxes(-1,-2);L=np.linalg.inv(np.linalg.cholesky(G))
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    raw=(W[:,3:]@N[...,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    k=np.linalg.eigvalsh(L@raw@L.swapaxes(-1,-2));x=W[:,0];bb=b@b
    w=1-2*(x@b)+bb*np.sum(x*x,axis=1);sh=2*np.sum((bb*x-b)*N,axis=1)
    return np.abs(w[:,None]*k+sh[:,None]).max(1)

def main():
    ctx.prec=192;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    K,ts,maps,proof=actual_selected()
    cg=np.load(p/'quadratic_world_second_slab_telescoping_subtree_addresses.npz')['merged']
    y=centers(cg);q=np.vstack([y[:,1:],points((97,109),.387)])
    _,idx=np.unique(np.rint(q*2**23).astype(np.int64),axis=0,return_index=True);q=q[np.sort(idx)]
    B=Basis(q,*SH,2);k1=B.jets(K[1]/DEN);dk=B.jets((K[2]-K[1])/DEN)
    A=Basis(points((131,149),.673),*SH,1);a1=A.jets(K[1]/DEN);ad=A.jets((K[2]-K[1])/DEN)
    aa=A.jets(K[0]/DEN);b0=maps['centers'][0]/int(maps['denominator'])
    def measure(a,b):
        x=a[:,0];w=1-2*(x@b)+(b@b)*np.sum(x*x,axis=1)
        return np.mean(np.linalg.norm(np.cross(a[:,1],a[:,2]),axis=1)/w**2)
    A0=measure(aa,b0);a,b=map(float,ts[1:3]);dt=b-a
    @lru_cache(maxsize=2048)
    def area(u):
        h=u*u*(3-2*u);bg=param_numeric(maps,np.array([a+u*dt]))[0]
        return float(measure(a1+h*ad,bg)/A0)
    mask=(maps['knots']>a)&(maps['knots']<b)
    breaks=np.unique(np.r_[0.,(maps['knots'][mask]-a)/dt,1.])
    times=np.unique(np.r_[breaks,np.linspace(0,1,129),np.linspace(0,.18,97)])
    scores=[]
    for u in times:
        h=u*u*(3-2*u);bg=param_numeric(maps,np.array([a+u*dt]))[0]
        v=curvature(k1+h*dk,bg)*np.sqrt(area(float(u)))
        for j in np.argsort(-v)[:4]:scores.append((v[j],u,q[j,0],q[j,1]))
    used=set();candidates=[];unit=np.ones(6)
    for value,u,x,y0 in sorted(scores,reverse=True):
        key=(int(u*32),int(x*SH[0]*2),int(y0*SH[1]*2))
        if key in used:continue
        used.add(key);i=min(len(breaks)-2,max(0,int(np.searchsorted(breaks,u,side='right'))-1));left,right=breaks[i:i+2]
        def fn(z):return -float(sample(K,ts,maps,1,z,unit,1.)[0])*np.sqrt(area(float(z[0])))
        init=np.array([u,x,y0]);op=minimize(fn,init,method='L-BFGS-B',bounds=[(left,right),(max(0.,x-.012),min(1.,x+.012)),(max(0.,y0-.012),min(1.,y0+.012))],options=dict(maxiter=70,ftol=8.e-15,gtol=2e-8))
        v=op.x if np.isfinite(op.fun) and op.fun<=fn(init) else init
        candidates.append((-fn(v),v.copy()))
        if len(used)>=36:break
    # A worst site at a knot can be approached from either clock branch.
    # Include all breakpoints and the three highest refined material positions.
    for u in breaks:
        for _,z in sorted(candidates,key=lambda q:q[0],reverse=True)[:3]:
            r=z.copy();r[0]=u;candidates.append((-fn(r),r))
    selected=[];labels=set()
    for v,y in sorted(candidates,key=lambda r:r[0],reverse=True):
        key=round(float(y[0])*2**22)
        if key in labels:continue
        selected.append((v,y));labels.add(key)
        if len(selected)==14:break
    tree=proof['diameter_tree'];Dlo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    samples=[];boxes={};blend={};Q=2**26
    for i,(v,y) in enumerate(selected):
        r=box_value(K,ts,maps,1,y,unit,Dlo,arb(1));tt=r['time'];h=F(r['blend'])
        bl,bh,_=b_slab(tt,tt,maps['knots'],maps['centers'],int(maps['denominator']))
        boxes[i]=[*map(int,bl),*map(int,bh)];l=(h*Q).__floor__();u=(h*Q).__ceil__();blend[i]=(l/Q,u/Q)
        samples.append(dict(value=float(v),**r))
    H=integrate(K,ts,maps,list(boxes),boxes,divisions=8,blend_intervals=blend)
    def av(q):return arb(float(q.l)).union(arb(float(q.h)))
    ref=av(H[-1])
    for i,s in enumerate(samples):
        ratio=av(H[i])/ref;s['area_quotient']=str(ratio)
        s['radius_ratio_lower']=str((Dlo*arb(s['raw_curvature'])*ratio.lower().sqrt()/10).lower())
    worst=max(samples,key=lambda s:float(arb(s['radius_ratio_lower']).mid()))
    print('actual synchronized maximal area and focal direction',len(times),len(q),worst,'other true-clock bounds',[(s['time'],float(arb(s['radius_ratio_lower']).mid())) for s in samples],flush=True)
    report(o,'actual_true_clock_focal_extrema_and_separately_integrated_whole_surface_areas_of_the_second_slab.json',
        dict(coarse_time_count=len(times),material_count=len(q),knots=breaks.tolist(),initial_area=str(ref),points=samples,worst=worst,
             strict_failure=bool(arb(worst['radius_ratio_lower'])>1)))
if __name__=='__main__':main()
