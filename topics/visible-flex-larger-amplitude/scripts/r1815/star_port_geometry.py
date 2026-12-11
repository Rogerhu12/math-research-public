"""Registered radial-graph data for the entire four-turn shoulder; Cartesian material coordinates."""
from functools import lru_cache
import numpy as np
from scipy.integrate import quad
import four_turn_rim as ref

TAU=2*np.pi
HC=4*6.54/TAU
K=1/36
R=1.2
EPS=.0002
ez=np.array([0.,0.,1.])
E=np.array([[1.,0,0],[0,1.,0],[-1.,0,0],[0,-1.,0]])
F=np.roll(E,-1,axis=0)
dot=lambda x,y:(x*y).sum(axis=-1)
norm=lambda a:np.sqrt(dot(a,a))
cross=lambda a,b:a[:,0]*b[:,1]-a[:,1]*b[:,0]
wrap=lambda x:(x+np.pi)%TAU-np.pi


def belt(t,y,q):
    y,q=np.broadcast_arrays(y,q);Y=y.ravel();X=(q.ravel()%TAU)*HC
    j=np.minimum(np.floor(X/6.54).astype(int),3);x=X-j*6.54
    const=[ref.constants(float(t),i) for i in range(4)]
    par=lambda z:np.array([c[z] for c in const])[j]
    k,h,c,s,B,S,u0,b,A,Z,M,Is=[par(i) for i in range(12)]
    first=x<=b+k*Y;last=x>=6.54-b+k*Y;plane=first|last
    jj=(j+last.astype(int))%4;e=E[jj];f=F[jj]
    kp=np.where(last,-k,k);zp=np.where(last,-Z,Z)
    P=(x-6.54*last)[:,None]*e+(-A+kp*Y)[:,None]*f+(zp+h*Y)[:,None]*ez
    Ty=kp[:,None]*f+h[:,None]*ez;Tx=e.copy()
    yy=np.zeros_like(P);xy=np.zeros_like(P);xx=np.zeros_like(P)
    g=~plane
    if np.any(g):
        ee,ff=E[j[g]],F[j[g]]
        p=(ee-ff)/np.sqrt(2);qq=(ee+ff)/np.sqrt(2)
        rr=np.sqrt(2)*s[g,None]*qq+(c[g]*h[g])[:,None]*ez
        dd=(c[g]*h[g])[:,None]*qq-np.sqrt(2)*s[g,None]*ez
        u=c[g]*(x[g]-6.54/2)-s[g]*Y[g];v=s[g]*(x[g]-6.54/2)+c[g]*Y[g]
        av=abs(u);angle=u.copy();mm=np.sin(u)
        aa=np.cos(u)-np.cos(u0[g])+EPS*Is[g];curv=np.ones(len(u))
        for z in np.flatnonzero(av>u0[g]):
            w=np.clip((av[z]-u0[g][z])/EPS,0.,1.);uf=u0[g][z]
            ph=const[j[g][z]][12]
            angle[z]=np.sign(u[z])*ph(w)
            mm[z]=np.sign(u[z])*(np.sin(uf)+EPS*quad(lambda t:np.cos(ph(t)),0,w)[0])
            aa[z]=EPS*quad(lambda t:np.sin(ph(t)),w,1.)[0]
            if w<=0:curv[z]=1.
            elif w>=1:curv[z]=0.
            else:curv[z]=1/(1+np.exp(np.clip(-1/w+1/(1-w),-700,700)))
        W=-np.sin(angle)[:,None]*p+np.cos(angle)[:,None]*dd
        N=-np.cos(angle)[:,None]*p-np.sin(angle)[:,None]*dd
        P[g]=((b[g]+A[g])/np.sqrt(2)+aa)[:,None]*p+v[:,None]*rr+mm[:,None]*dd
        Tx[g]=c[g,None]*W+s[g,None]*rr;Ty[g]=-s[g,None]*W+c[g,None]*rr
        yy[g]=(s[g]**2*curv)[:,None]*N;xy[g]=(-s[g]*c[g]*curv)[:,None]*N
        xx[g]=(c[g]**2*curv)[:,None]*N
    return np.stack([P,Ty,HC*Tx,yy,HC*xy,HC**2*xx])


def height(t,hi):
    if hi:return 4.35+.77*t
    _,h,_,_,B,S,_,_,_,_,M,*_=ref.constants(float(t),0)
    return 1.22+h*(S/np.sqrt(2)+1.044)+M-np.sin(B)


def primitive(r):
    return .5*(r*np.sqrt(1-K*r*r)+np.arcsin(np.sqrt(K)*r)/np.sqrt(K))


def disk(t,s,q,hi):
    s,q=np.broadcast_arrays(s,q);s=s.ravel();q=q.ravel()
    r=R-s/np.sqrt(1-K*R*R)
    for _ in range(3):
        r-=(primitive(r)-primitive(R)+s)/np.sqrt(1-K*r*r)
    a=1/8+(2/9-1/8)*t;b=-K/a
    cx=np.sin(q);cy=-np.cos(q);x=r*cx;y=r*cy
    def comp(z,k):
        d=K+k*k;A=np.sqrt(1-d*z*z)
        return (z*A+np.arcsin(np.sqrt(d)*z)/np.sqrt(d))/2,A,-d*z/A
    u,A,Ax=comp(x,a);v,B,By=comp(y,b)
    z0=np.zeros_like(r);one=np.ones_like(r);stack=np.column_stack
    P=stack([u,v,height(t,hi)+(a*x*x+b*y*y)/2])
    px=stack([A,z0,a*x]);py=stack([z0,B,b*y])
    pxx=stack([Ax,z0,a*one]);pyy=stack([z0,By,b*one])
    T=px*cx[:,None]+py*cy[:,None];W=-px*cy[:,None]+py*cx[:,None]
    rcol=r[:,None];cc=cx[:,None];ss=cy[:,None]
    rs=-1/np.sqrt(1-K*r*r);rss=K*r/(1-K*r*r)**2
    return np.stack([P,T*rs[:,None],rcol*W,
                     (pxx*cc**2+pyy*ss**2)*rs[:,None]**2+T*rss[:,None],
                     (W+rcol*(pyy-pxx)*cc*ss)*rs[:,None],
                     rcol**2*(pxx*ss**2+pyy*cc**2)-rcol*T])


def lift(P,q):
    base=q-np.pi/2
    return base+wrap(np.arctan2(P[:,1],P[:,0])-base)


def inverse(hard,theta):
    x0=np.floor((theta+np.pi/2)/(np.pi/2))*(np.pi/2)
    lo=x0.copy();up=x0+np.pi/2
    x=np.clip(theta+np.pi/2,lo,up)
    for _ in range(22):
        z=hard(x);e=lift(z[0],x)-theta
        if np.max(abs(e))<2e-13:break
        v=cross(z[0],z[2])/np.sum(z[0,:,:2]**2,axis=-1)
        cand=x-e/v
        lo=np.where(e<0,x,lo);up=np.where(e>0,x,up)
        good=(cand>=lo)&(cand<=up)
        x=np.where(abs(e)<4e-14,x,np.where(good,cand,(lo+up)/2))
    z=hard(x)
    if np.max(abs(lift(z[0],x)-theta))>1.e-7:
        raise ValueError('registered angle inverse')
    return z


def slopejet(z):
    P,S,T,SS,ST,TT=z;U=P[:,:2];r=norm(U)
    rs=dot(U,S[:,:2])/r;rt=dot(U,T[:,:2])/r
    ths=cross(U,S)/r**2;tht=cross(U,T)/r**2
    p=P[:,2]/r;ps=(S[:,2]-p*rs)/r;pt=(T[:,2]-p*rt)/r
    ds=-ths/tht
    def second(X,Y,XY,rx,ry,px,py,thx):
        rxy=(dot(X[:,:2],Y[:,:2])+dot(U,XY[:,:2])-rx*ry)/r
        txy=(cross(Y,X)+cross(U,XY))/r**2-2*ry*thx/r
        return (XY[:,2]-p*rxy-px*ry-py*rx)/r,txy
    pss,tss=second(S,S,SS,rs,rs,ps,ps,ths)
    pst,tst=second(S,T,ST,rs,rt,ps,pt,ths)
    ptt,ttt=second(T,T,TT,rt,rt,pt,pt,tht)
    dds=-(tss+2*ds*tst+ds**2*ttt)/tht
    return p,ps+pt*ds,pss+2*ds*pst+ds**2*ptt+pt*dds


def integrated(z,j):
    return sum(c*z**(2*i+j+1)/(2*i+j+1) for i,c in enumerate((1,-4,6,-4,1)))


def slope(l,L,z0,z1):
    p0,v0,w0=z0;p1,v1,w1=z1
    gap=p1-p0
    if min(v0.min(),v1.min(),gap.min())<=0:raise ValueError('slope orientation')
    r0=w0/v0;r1=-w1/v1
    d=1/(3/L+3*(v0+v1)/gap+np.sqrt(1+r0*r0)+np.sqrt(1+r1*r1))
    def integral(z,v,r):
        return v*d*(integrated(z,0)+r*d*integrated(z,1)+(.5*r*d)**2*integrated(z,2))
    z=np.clip(l/d,0,1);zz=np.clip((L-l)/d,0,1)
    a=(gap-integral(1.,v0,r0)-integral(1.,v1,r1))/(L-2*d*integrated(1.,0))
    g0=integral(z,v0,r0)-a*d*integrated(z,0)
    g1=integral(1.,v1,r1)-integral(zz,v1,r1)-a*d*(integrated(1.,0)-integrated(zz,0))
    return (a*l+g0+g1)/gap


def features(t,l,q,L,hi):
    l,q=np.broadcast_arrays(l,q);l=l.ravel();q=q.ravel()
    raw=l.copy();l=np.clip(l,0,L);s=l/L;b=s**3*(10-15*s+6*s*s)
    O=belt(t,1.04+.002*np.tanh(l/.002),q)[0]
    I=disk(t,.002*np.tanh((l-L)/.002),q,hi)[0]
    th=(1-b)*lift(O,q)+b*lift(I,q)
    p0=slopejet(inverse(lambda ph:belt(t,1.04,ph),th))
    p1=slopejet(inverse(lambda ph:disk(t,0.,ph,hi),th))
    u=slope(l,L,p0,p1)
    lr=(1-b)*np.log(norm(O))+b*np.log(norm(I))
    gap=p1[0]-p0[0]
    pb=p0[0].copy()
    inside=((raw>=0)&(raw<=L)).astype(float)
    for mask,fn in [(raw<0,lambda m:belt(t,1.04+raw[m],q[m])[0]),
                    (raw>L,lambda m:disk(t,raw[m]-L,q[m],hi)[0])]:
        if mask.any():
            P=fn(mask);th[mask]=lift(P,q[mask]);lr[mask]=np.log(norm(P))
            pb[mask]=P[:,2]/norm(P[:,:2]);u[mask]=0.;gap[mask]=1.
    return np.stack([s,th,pb,gap,u,lr,inside],axis=-1)


def raw_cloud(t,nq,hi):
    q=TAU*np.arange(nq)/nq
    pieces=[belt(t,y,q) for y in np.linspace(-1.04,1.04,7)]
    D=[]
    for r in np.linspace(.001,R,9):
        D.append(disk(t,primitive(R)-primitive(r),q,hi))
    def posn(Z):
        p=np.concatenate([y[0] for y in Z])
        n=np.concatenate([np.cross(y[2],y[1]) for y in Z])
        return p,n/norm(n)[:,None]
    b,n=posn(pieces);p,m=posn(D)
    J=np.array([[0.,-1,0],[1.,0,0],[0,0,-1.]])
    return np.concatenate([b,p,p@J.T]),np.concatenate([n,m,m@J.T])


def calibration():
    err=0.
    for t in (0.,.23,.61,1.):
        q=np.arange(193)*TAU/193
        a=belt(t,1.04,q)
        b=ref.rim(t,len(q))
        err=max(err,np.max(abs(a[0]-b[0])),np.max(abs(a[1]-b[1])),
                np.max(abs(a[2]/HC-b[2])),np.max(abs(a[3]-b[3])),np.max(abs(a[4]/HC-b[4])))
    print('HARD_SOURCE_ERROR',err,flush=True)
    assert err<1e-10
