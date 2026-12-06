"""Genuine stationary spherical lower caps. Upper development is restored from its first saved physical grid."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.optimize import minimize
import evaluate as old
def nearest(rho,zz,R,c,s):
    length=np.hypot(rho,zz)
    on_sphere=zz<=s*length
    return np.where(on_sphere,abs(length-R),np.hypot(rho-R*c,zz-R*s))
def swept_near(rlo,rhi,z,R,c,s):
    # At fixed height use endpoints, the closest rim radius, sphere crossing, and meridian branch change.
    def cap(x):return np.minimum(np.maximum(x,rlo),rhi)
    val=np.minimum(nearest(rlo,z,R,c,s),nearest(rhi,z,R,c,s))
    val=np.minimum(val,nearest(cap(R*c),z,R,c,s))
    val=np.minimum(val,nearest(cap(np.sqrt(np.maximum(0.,R*R-z*z))),z,R,c,s))
    if abs(s)>1.e-12:val=np.minimum(val,nearest(cap(z*c/s),z,R,c,s))
    return val
def far(rho,zz,R,c,s):
    length=np.hypot(rho,zz)
    return np.where(-zz<=s*length,length+R,np.hypot(rho+R*c,zz-R*s))
def support(vz,vh,R,cz,co,si):
    length=np.hypot(vz,vh)
    return cz*vz+R*np.where(vz<=si*length,length,co*vh+si*vz)
def mesh(X,N,ns,na):
    u=np.arange(0,X.shape[1],max(1,X.shape[1]//na))
    i=np.unique(np.r_[np.linspace(0,len(X)-1,ns).astype(int),len(X)-1])
    return X[i][:,u].reshape(-1,3),N[i][:,u].reshape(-1,3)
def make_support(sgrid=29,azgrid=28):
    uz=np.cos(np.linspace(0,np.pi,sgrid));az=np.linspace(0,2*np.pi,azgrid,endpoint=False)
    U,V=np.meshgrid(uz,az);z=U.ravel();r=np.sqrt(1-z*z)
    return z,r,r*np.cos(V.ravel()),r*np.sin(V.ravel())
def marker(X,L,H,o,S,c,s,spherical):
    z,r,x,y=spherical
    strong,weak=X[0],X[1]
    # Upper elevation difference at corresponding material marks, including both signs on each true axis.
    valx=L*weak[2]+H-(L*strong[2]+H)*z
    valy=L*strong[2]+H-(L*weak[2]+H)*z
    mx=np.maximum(valx+abs(L*strong[0]*x),valy+abs(L*weak[1]*y))
    mn=np.minimum(valx-abs(L*strong[0]*x),valy-abs(L*weak[1]*y))
    t=1-z;mid=-o[0]*x-o[1]*y
    lmax=mid+support(t,r,S,o[2],c,s)
    lmin=mid-support(-t,r,S,o[2],c,s)
    return float(.5*(np.maximum(mx,lmax)-np.minimum(mn,lmin)).min())
def metrics(X,N,axes,K,S,gamma,shift,L,H,sph,all_values=False):
    c,s=np.cos(gamma),np.sin(gamma);o=np.array([0.,shift,-S*s]);z0=H+S*s
    W=L*X
    pos=[W+j*N for j in (-1,0,1)]
    gaps=[]
    for i,j,m in old.pairs:
        V=pos[i+1];r=np.hypot(V[:,0],V[:,1]);zz=V[:,2]+z0
        gaps.append(float(swept_near(abs(r-shift),r+shift,zz,S+j,c,s).min())-m)
    def diameter(radius,terminal):
        V=W-radius*N
        xy=np.hypot(V[:,1],V[:,0]-shift) if terminal else np.hypot(V[:,0],V[:,1]-shift)
        return 2*radius+float(far(xy,V[:,2]+z0,S-radius,c,s).max())
    D0=diameter(1.,False)
    inside=pos[0];bound=2+2*np.max(np.hypot(np.linalg.norm(inside[:,:2],axis=1),inside[:,2]-.5*(inside[:,2].min()+inside[:,2].max())))
    D0=max(D0,bound,2+2*(S-1)*(1. if s>=0 else c))
    amp=marker(axes,L,H,o,S,c,s,sph)
    req=0.;high=1.2
    for _ in range(16):
        mid=(req+high)/2
        if diameter(mid,False)>10*mid:req=mid
        else:high=mid
    D1=diameter(req,True)
    score=min(min(gaps),10-D0,amp-3,1-K/L)
    if all_values:
        return dict(radius=S,gamma=gamma,shift=shift,L=L,H=H,score=score,cross=gaps,D0=D0,marked=amp,
                    curvature=1-K/L,required=req,D1=D1,unmarked=(D1-10)/2)
    return score,D1
def run(path,k,group,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with np.load(path) as f:
        j=f['selected_circles'][k+2];X=f['six'][:j+1,0].copy();N=f['frame'][:j+1,...,2].copy()
        X[...,2]*=-1;N[...,:2]*=-1
        K=float(np.max(f['curvature_bound'][:j+1]))
    axes=X[-1,[0,X.shape[1]//4]]
    W,M=mesh(X,N,8,28);fine,fn=mesh(X,N,22,80)
    ss=make_support(19,16);sf=make_support(73,80)
    inputs=[(r,g,s) for r in (1.22,1.55,1.9,2.25,2.60,3.05) for g in (-.60,-.30,0.,.35,.65) for s in (.18,.62)]
    results=[]
    for j,(S,ga,shift) in enumerate(inputs):
        if j%4!=group:continue
        z=[]
        for L in np.linspace(max(K+.003,2.40),2.67,6):
            for H in np.linspace(3.,6.1,20):
                val,dia=metrics(W,M,axes,K,S,ga,shift,L,H,ss)
                z.append((val,dia,L,H))
        candidates=[]
        for terminal in (False,True):
            def val(v):
                score,d1=metrics(W,M,axes,K,S,ga,shift,*v,ss)
                return min(score,d1-10) if terminal else score
            top=max(z,key=lambda a:min(a[0],a[1]-10) if terminal else a[0])
            sol=minimize(lambda v:-val(v),top[-2:],method='Nelder-Mead',bounds=[(K+.001,2.72),(2.75,6.50)],
                         options={'maxiter':65,'xatol':.0002,'fatol':.0001})
            v=sol.x if -sol.fun>=val(top[-2:]) else top[-2:]
            row=metrics(fine,fn,axes,K,S,ga,shift,*v,sf,True)
            row['optimized_terminal']=terminal
            candidates.append(row)
        results.extend(candidates)
        (out/'actual-static-sphere-and-positive-exit.json').write_text(json.dumps(results,separators=(',',':')))
    positive=[r for r in results if r['score']>0]
    allsix=[r for r in positive if r['D1']>10]
    print('STATIONARY_SPHERICAL_CAP',k,group,len(results),len(positive),len(allsix),
          json.dumps(sorted(results,key=lambda r:-min(r['score'],r['D1']-10))[:3],separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
