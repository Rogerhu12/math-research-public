"""Two independent hard disks and a free physical annulus, with their true six-jets."""
import numpy as np
from numpy.polynomial.legendre import leggauss
PI=np.pi; LIM=PI/4; AMP=.075; SCALE=.92
W=np.array([.58,-.325,.75]);W/=np.linalg.norm(W)
C=np.array([-.95,-1.25,-.10])+.135*W
Q=C+2.18*W
M=np.array([-.0672071,-1.5809357,1.3798040])
O=np.array([.08,-1.965,.525])
A0=-.375;A1=.975;A2=.045;DELTA=.085
GQ,GW=leggauss(40)
def unit(a):
    return a/np.linalg.norm(a,axis=-1,keepdims=True)
def coords(x,k):
    x=np.asarray(x,float);c=np.clip(x,-LIM,LIM)
    def integ(d):
        tau=(d+LIM)/2;v=-LIM+tau[...,None]*(GQ+1)
        return tau*(np.sqrt(1-k*k*np.sin(2*v)**2)@GW)
    root=np.sqrt(1-k*k)
    f=np.sin(2*c);der=np.where(np.abs(x)<LIM,2*np.cos(2*c),0)
    dx=integ(c)-integ(np.asarray(LIM))+(x-c)*root
    zz=k*(-.5*np.cos(2*c)+(x-c)*np.sign(c))
    ss=k*f;cc=np.sqrt(1-ss**2);ds=k*der
    return dx,zz,cc,ss,-ss*ds/cc,ds
def surface(x,y,mu):
    ax,az,ac,as0,acc,ass=coords(x,mu*AMP);by,bz,bc,bs,bcc,bss=coords(y,-AMP/mu)
    t=np.array([np.sqrt(1-(AMP*mu)**2),0,AMP*mu]);u=np.array([0,np.sqrt(1-(AMP/mu)**2),-AMP/mu])
    H=np.stack([t,(u+AMP*AMP*t)/np.sqrt(1-AMP**4),np.cross(t,u)/np.sqrt(1-AMP**4)])
    z=np.zeros_like(x)
    return tuple(SCALE*np.stack(k,axis=-1)@H.T for k in [(ax,by,az+bz),(ac,z,as0),(z,bc,bs),(acc,z,ass),(z,bcc,bss)])
def lower(r,ang,mu):
    rr,theta=np.broadcast_arrays(r,ang);co=np.cos(theta);si=np.sin(theta)
    sx=A1*co+A2*si;sy=A1*co-A2*si
    tx=-A1*si+A2*co;ty=-A1*si-A2*co
    P,Ax,Ay,Hx,Hy=surface(A0+rr*sx,A0+rr*sy,mu)
    def combine(V,x,W,y):return V*x[...,None]+W*y[...,None]
    radial=combine(Ax,sx,Ay,sy);t0=combine(Ax,tx,Ay,ty)
    rr1=rr[...,None]
    return np.stack([P,radial,rr1*t0,combine(Hx,sx*sx,Hy,sy*sy),
                     t0+rr1*combine(Hx,sx*tx,Hy,sy*ty),
                     -rr1*radial+rr1**2*combine(Hx,tx*tx,Hy,ty*ty)],axis=-2)
def frame(mu):
    P,X,Y,H,T=surface(np.array(A0),np.array(A0),mu)
    e=unit(Q-P);u=unit(X+Y-e*np.dot(X+Y,e))
    return P,e,u,np.cross(u,e)
U=frame(10)[2];U=unit(U-np.dot(U,W)*W);V=np.cross(U,W)
def upper(r,ang):
    rr,theta=np.broadcast_arrays(r,ang);e=np.cos(theta)[...,None]*U+np.sin(theta)[...,None]*V
    f=-np.sin(theta)[...,None]*U+np.cos(theta)[...,None]*V
    co=np.cos(DELTA*rr)[...,None];si=np.sin(DELTA*rr)[...,None]
    n=co*W+si*e
    return np.stack([C+2.18*n,2.18*DELTA*(-si*W+co*e),2.18*si*f,
                     -2.18*DELTA**2*n,2.18*DELTA*co*f,-2.18*si*e],axis=-2)
def step(x):
    z=np.clip(x,0,1);d=((x>0)&(x<1)).astype(float)
    return z**3*(10+z*(-15+6*z)),d*30*z*z*(1-z)**2,d*60*z*(1-z)*(1-2*z)
def blend(W,a,au,auu):
    a,au,auu=[m[...,None] for m in (a,au,auu)]
    X,B,D,H,J,K=np.moveaxis(W,-2,0)
    return np.stack([a*X,a*B+au*X,a*D,a*H+2*au*B+auu*X,a*J+au*D,a*K],axis=-2)
def rescale_radial(W,c):
    return W*np.array([1,c,1,c*c,c,1])[:,None]
def annulus(y,theta,mu,bulge=.92):
    t,ang=np.meshgrid(np.asarray(y),np.asarray(theta),indexing='ij')
    P,e,u,v=frame(mu);co=np.cos(ang)[...,None];si=np.sin(ang)[...,None]
    def profile(lo,hi,m):
        return ((1-t)*lo+t*hi+m*np.sin(PI*t),hi-lo+m*PI*np.cos(PI*t),-m*PI**2*np.sin(PI*t))
    a,da,dda=profile(1.03,.185,bulge);b,db,ddb=profile(.085,.185,bulge*.98)
    def mix(a,b,der=0):
        if der==0:return a[...,None]*co*u+b[...,None]*si*v
        return -a[...,None]*si*u+b[...,None]*co*v
    cen=P+t[...,None]*(Q-P)
    mid=np.stack([cen+mix(a,b),Q-P+mix(da,db),mix(a,b,1),mix(dda,ddb),mix(da,db,1),-mix(a,b)],axis=-2)
    lo=rescale_radial(lower(1+.90*t,ang,mu),.90)
    hi=rescale_radial(upper(1+2.0*(1-t),ang),-2.0)
    d,dp,ddp=step(t/.40);f,fp,ffp=step((1-t)/.36)
    return mid+blend(lo-mid,1-d,-dp/.40,-ddp/.40**2)+blend(hi-mid,1-f,fp/.36,-ffp/.36**2)
def physical_mesh(y,theta,mu,soft=None):
    r=np.linspace(0,1,11);ang=np.asarray(theta);nr=len(r);nu=len(ang)
    rr,uu=np.meshgrid(r[1:],ang,indexing='ij')
    a,b=lower(rr,uu,mu),upper(rr,uu)
    if soft is None:soft=annulus(y,theta,mu)
    x,n=[],[]
    def add(P,N):x.append(np.asarray(P).reshape(-1,3));n.append(np.asarray(N).reshape(-1,3))
    Lp,Lx,Ly,_,_=surface(np.array(A0),np.array(A0),mu)
    add(Lp,-unit(np.cross(Lx,Ly)))
    def rings(J,orient):
        add(J[...,0,:],orient*unit(np.cross(J[...,1,:],J[...,2,:])))
    rings(a,1);rings(soft[1:-1],1);rings(b[::-1],-1);add(Q,W)
    x=np.vstack(x);n=np.vstack(n);rows=(len(x)-2)//nu;last=len(x)-1;tri=[]
    for j in range(nu):
        k=(j+1)%nu;tri.append([0,1+j,1+k]);tri.append([1+(rows-1)*nu+j,last,1+(rows-1)*nu+k])
    for k in range(rows-1):
        for j in range(nu):
            i=(j+1)%nu;h=1+k*nu
            tri.extend([[h+j,h+nu+j,h+nu+i],[h+j,h+nu+i,h+i]])
    return x,n,np.array(tri,dtype=np.int32)
def primary(mu):return surface(np.array(-1.35),np.array(-1.35),mu)[0]
