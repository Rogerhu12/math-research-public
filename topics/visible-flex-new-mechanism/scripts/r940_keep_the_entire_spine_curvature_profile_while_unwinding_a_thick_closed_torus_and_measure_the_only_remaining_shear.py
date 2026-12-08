"""Fixed full curvature of the spine by arclength on its spherical tangent image.
Quarter-turn with z reflection closes position after the reparameterization."""
import json
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.spatial.distance import pdist
from scipy.spatial import ConvexHull
TAU=2*np.pi
def integ(v):
    v=np.asarray(v);n=len(v);k=np.fft.fftfreq(n)*n;k[0]=1
    f=np.fft.fft(v,axis=0)/(1j*k).reshape((n,)+(1,)*(v.ndim-1));f[0]=0
    p=np.fft.ifft(f,axis=0).real;p-=p[:1].copy()
    return np.concatenate((p,np.zeros_like(p[:1])),axis=0)+np.linspace(0,TAU,n+1).reshape((n+1,)+(1,)*(v.ndim-1))*v.mean(axis=0)
def tangent(t,h,b,m=6):
    a=.30*(1-h);z=4*np.sqrt(.3)*(1-h)
    W=np.stack([-np.sin(t)-3*a*np.sin(3*t),np.cos(t)-3*a*np.cos(3*t),z*np.cos(2*t)+b*np.cos(m*t)],axis=-1)
    V=np.stack([-np.cos(t)-9*a*np.cos(3*t),-np.sin(t)+9*a*np.sin(3*t),-2*z*np.sin(2*t)-m*b*np.sin(m*t)],axis=-1)
    A=np.stack([np.sin(t)+27*a*np.sin(3*t),-np.cos(t)+27*a*np.cos(3*t),-4*z*np.cos(2*t)-m*m*b*np.cos(m*t)],axis=-1)
    w=np.linalg.norm(W,axis=1);T=W/w[:,None];P=np.cross(W,V);p=np.linalg.norm(P,axis=1)
    B=P/p[:,None];N=np.cross(B,T);sigma=p/w**2
    kg=np.sum(P*A,axis=1)*w**3/p**3
    return T,N,B,sigma,kg,w
def diameter(A):
    H=ConvexHull(A).vertices
    return float(np.max(pdist(A[H])))
def reach(A,T,kap):
    lo=1/max(kap);witness=None
    for j in range(0,len(A),48):
        d=A[None,:,:]-A[j:j+48,None,:];ll=np.sum(d*d,axis=-1)
        pr=np.cross(d,T[j:j+48,None,:]);n=np.linalg.norm(pr,axis=-1)
        val=np.divide(ll,2*n,out=np.full_like(ll,np.inf),where=(ll>1e-11)&(n>2e-14))
        ii=np.unravel_index(np.argmin(val),val.shape)
        if val[ii]<lo:lo=float(val[ii]);witness=[j+int(ii[0]),int(ii[1])]
    return lo,witness
def spline_u(x,y):
    if np.any(np.diff(x)<=0):raise ArithmeticError('the actual cumulative angle has a stationary unresolved interval')
    return CubicSpline(x,y)
def branch(t,h,C,last,m):
    if h==0:return 0.
    def f(b):return TAU*tangent(t,h,b,m)[3].mean()-C
    # Bidirectional continuation. At each new time only a scalar spherical length changes.
    offsets=np.geomspace(.001,1.80,22)
    grid=np.unique(np.r_[last,last-offsets,last+offsets,0])
    val=[f(b) for b in grid];roots=[]
    for l,r,a,b in zip(grid[:-1],grid[1:],val[:-1],val[1:]):
        if a==0:roots.append(l)
        if a*b<0:roots.append(brentq(f,l,r,xtol=1e-13))
    if not roots:raise ArithmeticError('no adjacent real amplitude brackets the fixed total turning')
    return min(roots,key=lambda q:abs(q-last))
def indicators(X,T,N,B,kap,shear,base,L):
    refX,RN,RB,old_shear=base
    n=len(X);i=n//8;j=5*n//8;u=TAU*np.arange(96)/96;cs=np.cos(u);sn=np.sin(u)
    marks=X[[i,j],None,:]+N[[i,j],None,:]*cs[None,:,None]+B[[i,j],None,:]*sn[None,:,None]
    init=refX[[i,j],None,:]+RN[[i,j],None,:]*cs[None,:,None]+RB[[i,j],None,:]*sn[None,:,None]
    pair=np.linalg.norm(marks[0]-marks[1],axis=-1);initial=np.linalg.norm(init[0]-init[1],axis=-1)
    diff=abs(pair-initial)/2;uid=int(np.argmax(diff))
    R,crit=reach(X,T,kap);diam=diameter(X)+2
    # Both first forms have first orthogonal scale 1-k*cos(u) and shear tau.
    log=np.max(2*np.arcsinh(abs(shear-old_shear)/(2*(1-kap))))
    return dict(axis_reach_screen=R,axis_active=crit,surface_reach_screen=min(1.,R-1),diameter=diam,
          kapmax=float(kap.max()),torsion_minmax=[float(shear.min()),float(shear.max())],log_gram_max=float(log),
          gram_extreme=[float(np.exp(-min(log,700))),float(np.exp(min(log,700)))],
          macro=float(diff[uid]),circle_mark=uid,initial_chord=float(initial[uid]),current_chord=float(pair[uid]),
          image_lower=max(0.,(diam-9.8)/2),same_pair_all_route_lower=float(L/2-(L/2)*kap.mean()))
def layout(n,nq,m):
    t=TAU*np.arange(nq)/nq;grid=np.r_[t,TAU];raw=tangent(t,0,0,m);C=TAU*raw[3].mean()
    S=3*integ(raw[-1]);L=S[-1];s=L*np.arange(n)/n;s0=spline_u(S,grid)(s)
    theta0=integ(raw[3]);ell=CubicSpline(grid,theta0)(s0)
    old=tangent(s0,0,0,m);kap=old[3]/(3*old[-1])
    hlist=np.linspace(0,1,25);out=[];save={};b=0.;base=None
    for ntime,h in enumerate(hlist):
        b=branch(t,h,C,b,m);bank=tangent(t,h,b,m);theta=integ(bank[3])
        phase=spline_u(theta,grid)(ell);T,N,B,sp,kg,ws=tangent(phase,h,b,m)
        X=(L/TAU)*integ(T)[:-1];X-=X.mean(axis=0);shear=kg*kap
        if base is None:base=(X,N,B,shear)
        g=indicators(X,T,N,B,kap,shear,base,L)
        g.update(h=float(h),b=float(b),spherical_speed_min=float(bank[3].min()),
            turning_residual=float(theta[-1]-C),position_closure=float(L*np.linalg.norm(T.mean(axis=0))),
            sample_curvature_integral=float(L*kap.mean()))
        out.append(g)
        if ntime in [0,6,12,18,24]:
            save['registered_'+str(m)+'_'+str(ntime)]=np.stack([X,T,N,B,np.c_[kap,shear,s]],axis=1)
    return dict(m=m,grid=[n,nq],L=float(L),total_turning=float(C),phases=out),save
def main():
    reports=[];stores={}
    for m in (6,10):
        for n,nq in ((384,1024),(1152,3072)):
            try:r,d=layout(n,nq,m)
            except ArithmeticError as e:
                reports.append(dict(m=m,grid=[n,nq],failure=str(e)));continue
            reports.append(r)
            if n==1152:stores.update(d)
    with open('complete-fixed-curvature-torus-transport-and-physical-geometry.json','w') as f:json.dump(reports,f)
    np.savez_compressed('registered-spines-frenet-frames-curvature-and-remaining-shear.npz',**stores)
    print('RESULT '+json.dumps([dict(m=r['m'],grid=r['grid'],failure=r.get('failure'),L=r.get('L'),
        C=r.get('total_turning'),end=r.get('phases',[None])[-1],worst_reach=min((a['surface_reach_screen'] for a in r.get('phases',[])),default=None),
        worst_mark=max((a['macro'] for a in r.get('phases',[])),default=None),
        min_spherical_speed=min((a['spherical_speed_min'] for a in r.get('phases',[])),default=None)) for r in reports],separators=(',',':')))
if __name__=='__main__':main()
