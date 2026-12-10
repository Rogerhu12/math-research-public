"""Develop the changed two-cell metric along the complete actual closed waist.
Meridian arclength s, material angle phi. The base arc normal points inward.
All angular fluxes act on the periodic circle, without a poststep closure force.
"""
import numpy as np
from pathlib import Path
import time,json,hashlib,sys
from r940_install_the_two_exact_quintic_cells_and_fit_the_real_forced_radial_jets_on_their_circular_sector import Orbit,Arc,jtab,SavedLayer,Family,Grid,pairs
pi=np.pi

def D(a,h):
    return (8*(np.roll(a,-1,axis=0)-np.roll(a,1,axis=0))+
        np.roll(a,2,axis=0)-np.roll(a,-2,axis=0))/(12*h)

def ab(a):return np.sqrt(np.sum(a*a,axis=-1))
def dot(a,b):return np.sum(a*b,axis=-1)

def radius(s,e,c,k,m):
    x=np.maximum(0.,1-s/e)
    h=m*(1-x**3)
    H=m*(s-e/4+e*x**4/4)
    I=m*(s*s/2-e*s/4+e*e*(1-x**5)/20)
    J=c*(1+k*I)
    return J,c*k*H,c*k*h/J,H,h,I

def physical(cfg,p,t):
    old=np.load(cfg["input"],allow_pickle=False)
    layers=[];rho=Orbit(cfg)
    for j,(nr,na,_) in enumerate(cfg['grids']):
        v=SavedLayer((old[f'radial{j}'],old[f'angular{j}']),nr,na)
        v.coef=old[f'level{j}'][len(rho.start):]
        layers.append(v)
    family=Family(layers)
    def fit(s):
        y=np.array([1-s/p[3]])
        obj=Grid(cfg,rho,[family],y,t)
        jets=obj.C@np.r_[1,p[3],p[:3]]+family.jets(obj.ops,family.coef)
        _,_,Y,_,_=obj.arc.curve(p[rho.end:len(rho.start)])
        for i,(dr,da) in enumerate(pairs):
            jets[i,:,:2]+=obj.W[i][0]*Y[da]
        return jets
    return fit

def complete_radius(cfg,p):
    n=cfg['nj'];L=p[3];rho=Orbit(cfg)
    ss=np.arange(n+1)*L/n
    from scipy.interpolate import BPoly,PPoly
    U=1-ss/L
    col=[jtab(rho,U,j)@p[:len(rho.start)]/(-L)**j for j in range(3)]
    P=PPoly.from_bernstein_basis(BPoly.from_derivatives(ss,np.stack(col,axis=1)))
    Q=P.derivative();R=P.derivative(2)
    stop=min(t for t in R.roots(extrapolate=False) if t>1.9*L/n)
    sk=np.linspace(.00001,stop,100)
    assert np.min(R(sk))>-1e-8
    def at(s):
        J=float(P(s));return J,float(Q(s)),float(R(s))/J
    return at,float(stop)

def start(cfg,p,n):
    rho=Orbit(cfg)
    v=np.linspace(0.,pi/2,n//4+1)
    arc=Arc(rho.waist,v)
    c,_,arr,_,data=arc.curve(p[rho.end:len(rho.start)])
    assert data["min_k"]>0
    # Complete both mirror images by the exact frame parities.
    t=np.arange(n)*2*pi/n
    i=np.arange(n)%(n//2)
    q=np.minimum(i,n//2-i)
    sx=np.where(np.cos(t)>=0,1,-1)
    sy=np.where(np.sin(t)>=0,1,-1)
    xy=arr[0,q]*np.column_stack([sx,sy])
    tangent=arr[1,q]*np.column_stack([sy,sx])/c
    E=np.column_stack([tangent,np.zeros(n)])
    V=np.column_stack([np.zeros((n,2)),np.ones(n)])
    N=np.cross(V,E)
    K=dot(arr[2,q]*np.column_stack([sx,sy]),N[:,:2])/c**2
    assert K.min()>0.
    X=np.column_stack([xy,np.full(n,cfg["halfdepth"])])
    F=np.column_stack([X,E,V,N])
    W=np.column_stack([c*K,np.zeros(n)])
    return W,F,c,data,t

def run(cfg,p,n,m,output):
    W,F,c,meta,t=start(cfg,p,n)
    h=2*pi/n;e=p[3]/cfg['nj'];k=meta['weak_curvature']
    dt0=cfg['max_step']/n
    r=cfg["R"]
    at,stop=complete_radius(cfg,p)
    end=n//4+1;fit=physical(cfg,p,t[:end])
    def coeff(s,W):
        J,j,d2,*_=at(s)
        Y,T=W.T; b=T/(J*J);a=(b*b-d2)*J/Y
        return J,j,d2,a,b,Y/J
    def rhs(s,W,F,dt):
        J,j,d2,a,b,circ=coeff(s,W)
        g=D(np.column_stack([b,J*a]),h)
        g[:,0]+=j*a
        if cfg['filter']>0:
            R=np.roll(W,-1,axis=0)-2*W+np.roll(W,1,axis=0)
            Q=np.roll(R,-1,axis=0)-2*R+np.roll(R,1,axis=0)
            g+=(cfg['filter']/dt0)*(np.roll(Q,-1,axis=0)-2*Q+np.roll(Q,1,axis=0))
        X,E,V,N=np.split(F,4,axis=1)
        v=b[:,None];u=a[:,None]
        return g,np.column_stack([V,v*N,u*N,-v*E-u*V])
    def details(s,W,F,travel,below):
        J,j,d2,a,b,circ=coeff(s,W)
        X,E,V,N=np.split(F,4,axis=1)
        v=.5*(abs(circ+a)+np.hypot(circ-a,2*b))
        z=int(np.argmax(v))
        def sup(A):return float(ab(A).max())
        err=[
            sup(D(X,h)-J*E),
            sup(D(E,h)+j*V-(J*circ[:,None])*N),
            sup(D(V,h)-j*E-(J*b[:,None])*N),
            sup(D(N,h)+(J*b[:,None])*V+(J*circ[:,None])*E)]
        ar=radius(s,e,c,k,m)
        if s>=2*e:ar=radius(2*e,e,c,k,m)
        jX=fit(s)
        actual=[X,-p[3]*V,J*E,(a*p[3]**2)[:,None]*N,-p[3]*(j*E+(J*b)[:,None]*N),
                J*(-j*V+(J*circ)[:,None]*N)]
        scales=[1,p[3],J,p[3]**2,p[3]*J,J*J]
        dif=[ab(x[:end]-u)/v for x,u,v in zip(actual,jX,scales)]
        d=[[float(w.max()),float(t[w.argmax()])] for w in dif]
        valid=s<=2*e+1e-10
        Y=F[:,3:].reshape(-1,3,3)
        loss=float(np.max(abs(Y@Y.swapaxes(1,2)-np.eye(3))))
        center=n//4
        return dict(s=float(s),travel=float(travel),minimum_Jc=float(W[:,0].min()),
            focal=float(r*v[z]),worst_angle=float(t[z]),worst_shape=[float(circ[z]),float(b[z]),float(a[z])],
            radius=sup(X),frame=loss,angular_error=err,center=float(a[center]),
            circular=float(-ar[4]/np.sqrt(1-ar[3]**2)) if valid else None,before_arrival=bool(below and valid),
            errors=d,entry=list(at(s)),
            axis=list(map(float,X[center])))
    travel=0.;s=0.;step=0
    samples=[];cross=None;peak=-1;best=None
    X0=F.copy();Y0=W.copy()
    for target in np.unique(np.r_[np.linspace(0.,stop,25),2*e]):
        while s<target-1.e-14:
            J,j,d2,a,b,circ=coeff(s,W)
            speed=np.max((np.sqrt(max(0.,d2))+abs(b))/(J*circ))
            dt=min(target-s,dt0,.4*h/max(.01,speed))
            if dt<1.e-12 or step>n*48:raise ArithmeticError('singular step')
            u,v=rhs(s,W,F,dt)
            p1,q1=rhs(s+dt/2,W+(dt/2)*u,F+(dt/2)*v,dt)
            p2,q2=rhs(s+dt/2,W+(dt/2)*p1,F+(dt/2)*q1,dt)
            p3,q3=rhs(s+dt,W+dt*p2,F+dt*q2,dt)
            for obs in [s+dt*.2113248654051871,s+dt*.7886751345948129]:
                if obs>2*e:continue
                rad=radius(obs,e,c,k,m)
                travel+=dt*.5*np.sqrt(rad[2])/(k*np.sqrt(1-rad[3]*rad[3]))
            W+=(dt/6)*(u+2*p1+2*p2+p3)
            F+=(dt/6)*(v+2*q1+2*q2+q3)
            s+=dt;step+=1
            if not np.isfinite(W).all() or W[:,0].min()<1e-5:
                raise ArithmeticError("circumferential inverse lost")
            J,j,d2,a,b,circ=coeff(s,W)
            focus=r*np.max(.5*(abs(circ+a)+np.hypot(circ-a,2*b)))
            early=travel<c*(pi/2-.758)
            if focus>peak:
                peak=float(focus);best=(s,W.copy(),F.copy(),travel,early)
            if focus>1. and cross is None:cross=details(s,W,F,travel,early)
            if focus>cfg['stop_at']:break
        if abs(s-2*e)<1e-11:
            nm=output/f'first-arrival-repaired-{n}.npz'
            np.savez_compressed(nm,s=s,J=at(s)[0],Jp=at(s)[1],field=W,spatial=F,angle=t)
            print('REPAIRED_PAIR',n,hashlib.sha256(nm.read_bytes()).hexdigest(),flush=True)
        samples.append(details(s,W,F,travel,travel<c*(pi/2-.758)))
        if peak>cfg['stop_at']:break
    row=dict(count=n,m=m,steps=step,goal=stop,start=meta,first=cross,
        worst=details(*best),end=samples[-1],cells=min(samples,key=lambda v:abs(v['s']-2*e)),trace=samples)
    print('WHOLE_BELT',json.dumps({k0:v0 for k0,v0 in row.items() if k0!='trace'}),flush=True)
    stem=output/f'joint-saddle-{n}-{m:.3f}'
    Path(str(stem)+'.json').write_text(json.dumps(row))
    file=Path(str(stem)+'.npz')
    np.savez_compressed(file,s=s,J=at(s)[0],Jp=at(s)[1],field=W,spatial=F,angle=t,at_peak=best[0],field_peak=best[1],
                          spatial_peak=best[2],initial_frame=X0,initial_field=Y0)
    print('FULL_WAVE',file.name,hashlib.sha256(file.read_bytes()).hexdigest(),flush=True)
    return row

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    inp=Path(cfg["input"])
    if hashlib.sha256(inp.read_bytes()).hexdigest()!=cfg["sha"]:raise ArithmeticError('parent')
    output=Path(sys.argv[2]);output.mkdir(exist_ok=True)
    p=np.load(inp,allow_pickle=False)['level2']
    for m in cfg['slopes']:
        for n in cfg['sizes']:
            try:run(cfg,p,n,m,output)
            except ArithmeticError as exc:
                print('LOST',n,m,str(exc),flush=True)
                break
if __name__=='__main__':main()
