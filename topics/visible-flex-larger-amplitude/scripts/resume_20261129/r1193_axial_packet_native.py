"""R1193 native top, frozen metric and derivatives of one evaluated Cartesian position.

NumPy/SciPy. Coordinates x,y are fixed material Cartesian coordinates on the lid.
All six-jet routines return broadcast_shape+(6,3) in P,Px,Py,Pxx,Pxy,Pyy order.
The all-real paper uses the exact flow and integral. Here a selectable RK4 flow
and a C1 Hermite density with its exact C2 prefix define ONE finite position.
Differentiate this same prefix, including its endpoint clock and inverse.
"""
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import betainc, beta

K=.18
W=.0615
ELL=.47
EDGE=.002
TMOL=.0005
ARC=np.array([0.,EDGE,ELL-EDGE,ELL,1-ELL,1-ELL+EDGE,1-EDGE,1.])
speed=np.array([[0,0,1,1],[1]*4,[1,1,0,0],[0]*4,
                [0,0,-1,-1],[-1]*4,[-1,-1,0,0]],float).T/(ELL-EDGE)
pulse=BPoly(speed,ARC,extrapolate=False).antiderivative()
pulse_integral=pulse.antiderivative()
pulse_derivative=pulse.derivative()
def square_bernstein(c):
    n=c.shape[0]-1
    out=np.zeros((2*n+1,c.shape[1]))
    for i in range(n+1):
        for j in range(n+1):
            out[i+j]+=c[i]*c[j]*(comb(n,i)*comb(n,j)/comb(2*n,i+j))
    return out
square_integral=BPoly(square_bernstein(pulse.c),ARC,extrapolate=False).antiderivative()
H1=float(pulse_integral(1.))
H2=float(square_integral(1.))
L2=3*K*K*W*H2
GRIP_Y=-2.5*W
def profile(y,t):
    y=np.asarray(y,float)
    left=-abs(y)
    active=left>=-3*W
    pos=np.clip((left+3*W)/W,0,3)
    cell=np.minimum(pos.astype(int),2)
    v=np.clip(pos-cell,0,1)
    angles=np.pi*(1-float(t))+2*np.pi*np.arange(3)/3
    c=np.cos(angles)
    # Zero sum is part of the closed profile at the actual cell boundary.
    c[2]=-c[0]-c[1]
    cs=np.r_[0.,np.cumsum(c)]
    h=pulse(v)
    hp=pulse_derivative(v)
    f=K*W*(cs[cell]*H1+c[cell]*pulse_integral(v))
    orient=np.where(y<=0,1.,-1.)
    fp=K*c[cell]*h*orient
    fpp=K*c[cell]*hp/W
    r=.5*K*K*h*h
    rp=K*K*h*hp*orient/W
    pref=.5*K*K*W*(cell*H2+square_integral(v))
    pref=np.where(y<=0,pref,L2-pref)
    return tuple(np.where(active,z,0.) for z in (f,fp,fpp,r,rp))+(pref,)

def _moll_mom(s):
    z=np.clip((s+1)/2,0,1)
    return betainc(9,9,z),.5*betainc(10,9,z),(5/19)*betainc(11,9,z)

def _plus2(t):
    t=np.asarray(t,float)
    vals=[np.where(t>=TMOL,t*t+TMOL*TMOL/19,0.),
          np.where(t>=TMOL,2*t,0.),np.where(t>=TMOL,2.,0.),
          np.zeros_like(t),np.zeros_like(t)]
    mid=abs(t)<TMOL
    if np.any(mid):
        s=t[mid]/TMOL
        m0,m1,m2=_moll_mom(s)
        z=s+1
        dens=(1-s*s)**8/(beta(.5,9)*TMOL)
        temp=[TMOL**2*(z*z*m0-4*z*m1+4*m2),
              2*TMOL*(z*m0-2*m1),2*m0,2*dens,
              (-32*s)*(1-s*s)**7/(beta(.5,9)*TMOL**2)]
        for i in range(5): vals[i][mid]=temp[i]
    return vals
def taper(x):
    x=np.asarray(x,float)
    shp=x.shape; u=np.abs(x).reshape(-1)
    raw=[np.zeros_like(u) for _ in range(5)]
    raw[0].fill(1.)
    for shift,c in ((.1405,1.),(.2675,-2.),(.3945,1.)):
        vv=_plus2(u-shift)
        for i in range(5): raw[i]-=2*c/.254**2*vv[i]
    for i in range(5):
        raw[i][u>=.395]=0.
        raw[i][u<=.14]=float(i==0)
        if i%2: raw[i]*=np.sign(x).reshape(-1)
    return [v.reshape(shp) for v in raw]
def clock(y):
    y=np.asarray(y,float)
    def pos(d):
        m0,m1,_=_moll_mom(d/.005)
        v=(d+.005)*m0-.01*m1
        s=np.clip(d/.005,-1,1)
        dens=np.where(abs(d)<.005,(1-s*s)**8/(beta(.5,9)*.005),0.)
        return v,m0,dens
    left=pos(y+.095);right=pos(y-.095)
    q=(left[0]-right[0])/.19
    return np.where(y<=-.1,0,np.where(y>=.1,1,q)),(left[1]-right[1])/.19,(left[2]-right[2])/.19

class D:
    def __init__(self,v,d=0.,dd=0.):
        self.v=np.asarray(v); self.d=d; self.dd=dd
    def __add__(self,b):
        if not isinstance(b,D): return D(self.v+b,self.d,self.dd)
        return D(self.v+b.v,self.d+b.d,self.dd+b.dd)
    __radd__=__add__
    def __neg__(self): return D(-self.v,-self.d,-self.dd)
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b): return (-self)+b
    def __mul__(self,b):
        if not isinstance(b,D):return D(self.v*b,self.d*b,self.dd*b)
        return D(self.v*b.v,self.d*b.v+self.v*b.d,
                 self.dd*b.v+2*self.d*b.d+self.v*b.dd)
    __rmul__=__mul__
    def __truediv__(self,b):
        if not isinstance(b,D):return self*(1/b)
        p=1/b.v
        return self*lift(b,p,-p*p,2*p**3)
    def sqrt(self):
        a=np.sqrt(self.v)
        return lift(self,a,.5/a,-.25/a**3)
def lift(x,value,first,second):
    return D(value,first*x.d,second*x.d*x.d+first*x.dd)
def envelope(x):
    v=taper(x.v)
    return tuple(lift(x,*v[i:i+3]) for i in range(3))

def flow(x,b,steps,need_b=False):
    # The optional tangent is the derivative of this RK scheme w.r.t. the final b.
    X=x; B=D(0.)
    ds=1/steps
    def rhs(xx,bb,s):
        a,j,jj=envelope(xx); aj=a*j
        z=b*s
        den=z*(j*j)*2+1
        vel=-aj/den
        if not need_b:return b*vel,D(0.)
        vx=-(j*j+a*jj)/den+aj*z*j*jj*4/(den*den)
        vz=aj*(j*j)*2/(den*den)
        return b*vel,vel+b*(vx*bb+vz*s)
    for i in range(steps):
        s=i*ds
        k1,v1=rhs(X,B,s); k2,v2=rhs(X+k1*(ds/2),B+v1*(ds/2),s+ds/2)
        k3,v3=rhs(X+k2*(ds/2),B+v2*(ds/2),s+ds/2)
        k4,v4=rhs(X+k3*ds,B+v3*ds,s+ds)
        X=X+(k1+k2*2+k3*2+k4)*(ds/6)
        if need_b:B=B+(v1+v2*2+v3*2+v4)*(ds/6)
    return X,B

def density(x,y,t,steps):
    f,fp,fpp,*_=profile(y,t)
    b=D(.5*f*f)
    X,B=flow(x,b,steps,True)
    a,j,jj=envelope(X)
    den=b*(j*j)*2+1
    be=a*a/den
    bx=a*j*2/den-a*a*b*j*jj*4/(den*den)
    bb=bx*B-a*a*j*j*2/(den*den)
    V=be*(fp*fp)
    S=(V+1).sqrt()
    sm=V/(S+1)
    sy=(bb*(f*fp**3)+be*(2*fp*fpp))/(S*2)
    return sm,sy
def grid(subdiv):
    local=np.unique(np.concatenate([np.linspace(lo,hi,subdiv+1) for lo,hi in zip(ARC[:-1],ARC[1:])]))
    # Adjacent cells share the same mathematical node. Use cell-local construction
    # without independent floating re-evaluations of a common positive endpoint.
    neg=np.concatenate([(-3+j+local[:-1])*W for j in range(3)]+[np.array([0.])])
    return np.r_[neg,-neg[-2::-1]]
def packed(z):
    return np.stack(np.broadcast_arrays(z.v,z.d,z.dd),axis=-1)
def prefixes(xs,t,subdiv,steps):
    y=grid(subdiv); h=np.diff(y)[None,:,None]
    sm,sy=density(D(xs[:,None],1.,0.),y[None,:],t,steps)
    v=packed(sm); der=packed(sy)
    a=v[:,:-1];b=h*der[:,:-1]
    c=3*(v[:,1:]-a)-h*(2*der[:,:-1]+der[:,1:])
    d=2*(a-v[:,1:])+h*(der[:,:-1]+der[:,1:])
    area=h*(a+b/2+c/3+d/4)
    I=np.concatenate((np.zeros((len(xs),1,3)),np.cumsum(area,axis=1)),axis=1)
    return y,I,(a,b,c,d)
def _read_prefix(ygrid,I,C,row,col,v):
    h=ygrid[col+1]-ygrid[col]
    u=(v-ygrid[col])/h
    a,b,c,d=[z[row,col] for z in C]
    u=u[:,None]
    im=I[row,col]+(h[:,None]*u)*(a+u*(b/2+u*(c/3+u*d/4)))
    sm=a+u*(b+u*(c+u*d))
    sy=(b+u*(2*c+u*3*d))/h[:,None]
    return im,sm,sy
def _active(x,y,t,subdiv,steps):
    # Rows share the physical prefix exactly when abs(x) agrees or both x are
    # in the true plateau. No X, time or envelope quantization is used.
    key=np.where(abs(x)<=.14,0.,abs(x))
    xs,inv=np.unique(key,return_inverse=True)
    result=np.empty((len(x),6,3))
    for start in range(0,len(xs),24):
        local=xs[start:start+24]
        take=np.flatnonzero((inv>=start)&(inv<start+len(local)))
        row=inv[take]-start
        xx=x[take];yy=y[take]; sign=np.sign(xx)
        gy,I,C=prefixes(local,t,subdiv,steps)
        aa,aj,ajj,*_=taper(xx)
        _,_,_,r,rp,pr=profile(yy,t)
        a2=.5*aa**2
        delta=I[row,-1,0]-a2*L2
        delta_x=I[row,-1,1]*sign-aa*aj*L2
        delta_xx=I[row,-1,2]-(aj*aj+aa*ajj)*L2
        q,qp,qpp=clock(yy)
        R=yy+a2*pr+delta*q
        Rx=aa*aj*pr+delta_x*q
        Rxx=(aj*aj+aa*ajj)*pr+delta_xx*q
        Ry=1+a2*r+delta*qp
        Rxy=aa*aj*r+delta_x*qp
        Ryy=a2*rp+delta*qpp
        col=np.empty(len(row),int)
        for j in np.unique(row):
            mask=row==j
            col[mask]=np.clip(np.searchsorted(gy+I[j,:,0],R[mask],side='right')-1,0,len(gy)-2)
        lower=gy[col].copy();upper=gy[col+1].copy()
        Y=np.clip(R-I[row,col,0],lower,upper)
        tol=4*np.finfo(float).eps
        for _ in range(64):
            pre,sm,sy=_read_prefix(gy,I,C,row,col,Y)
            gap=(Y-R)+pre[:,0]
            done=(abs(gap)<=tol)|(np.nextafter(lower,upper)>=upper)
            if np.all(done):break
            lower=np.where((gap<0)&~done,Y,lower)
            upper=np.where((gap>=0)&~done,Y,upper)
            n=Y-gap/(1+sm[:,0])
            n=np.where((n>lower)&(n<upper),n,(lower+upper)/2)
            Y=np.where(done,Y,n)
        pre,sm,sy=_read_prefix(gy,I,C,row,col,Y)
        S=1+sm[:,0]; Sy=sy[:,0]; Sx=sm[:,1]*sign
        Yx=(Rx-pre[:,1]*sign)/S; Yy=Ry/S
        Yxx=(Rxx-pre[:,2]-2*Sx*Yx-Sy*Yx**2)/S
        Yxy=(Rxy-Sx*Yy-Sy*Yx*Yy)/S; Yyy=(Ryy-Sy*Yy**2)/S
        f,fp,fpp,*_=profile(Y,t)
        def direction(dx,dy):
            v=D(Y,dx*Yx+dy*Yy,dx*dx*Yxx+2*dx*dy*Yxy+dy*dy*Yyy)
            h=lift(v,f,fp,fpp)
            X,_=flow(D(xx,dx,0.),h*h*.5,steps)
            z=envelope(X)[0]*h
            return np.stack(np.broadcast_arrays(X.v,v.v,z.v),axis=-1),np.stack(
                np.broadcast_arrays(X.d,v.d,z.d),axis=-1),np.stack(
                np.broadcast_arrays(X.dd,v.dd,z.dd),axis=-1)
        P,Px,Pxx=direction(1.,0.)
        _,Py,Pyy=direction(0.,1.)
        _,_,Psum=direction(1.,1.)
        result[take]=np.stack((P,Px,Py,Pxx,(Psum-Pxx-Pyy)/2,Pyy),axis=1)
    return result

def native(x,y,t,*,subdiv=6,flow_steps=3):
    """Unregistered top in material Cartesian coordinates, for arbitrary pairs."""
    if int(subdiv)!=subdiv or subdiv<1 or int(flow_steps)!=flow_steps or flow_steps<1:
        raise ValueError('positive integer prefix subdivisions and RK steps required')
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    sh=x.shape; x=x.ravel(); y=y.ravel()
    out=np.zeros((len(x),6,3));out[:,0,0]=x;out[:,0,1]=y
    out[:,1,0]=1;out[:,2,1]=1
    mask=(abs(x)<.395)&(abs(y)<3*W)
    if np.any(mask):
        out[mask]=_active(x[mask],y[mask],t,int(subdiv),int(flow_steps))
    return out.reshape(sh+(6,3))

def target_xy(x,y):
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    r=profile(y,0.)[3]
    bar_lambda=1+.5*taper(x)[0]**2*r
    return np.stack((np.ones_like(bar_lambda),np.zeros_like(bar_lambda),bar_lambda**2),axis=-1)
