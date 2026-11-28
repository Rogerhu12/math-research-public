#!/usr/bin/env python3
"""R802 physical six-jets on the complete turned section, both real flat lips, and Cartesian cap disks."""
from functools import lru_cache
import numpy as np
from scipy.special import betainc
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from r742_tilted_disk_two_jets import J,unary,trig,gather

C=1.24
ARC=2.10
FILLET=.27
B=.25
RHO=.154
E=1.e-6
L0=RHO*np.pi/2+E
T=L0+.006
ANGLE=np.pi/2+ARC+E/2
EL=FILLET*ANGLE+E
F0=ARC+E
TAIL=F0+EL

def smooth(x):
    v=np.clip(x,0.,1.);return v**3*(10+v*(-15+6*v))
def smoothp(x):
    v=np.clip(x,0.,1.);return 30*v*v*(1-v)**2
def prim(t):
    t=np.asarray(t);v=np.clip(t,0.,1.);return v**4*(2.5+v*(-3+v))+np.maximum(0.,t-1)
def turn(t,span,rate):
    t=np.clip(np.asarray(t,float),0.,span);v=np.minimum(t,span-t)
    amp=E*rate*prim(v/E)
    return np.where(t<=span/2,amp,rate*(span-E)-amp),rate*smooth(v/E),rate/E*smoothp(v/E)*np.sign(span/2-t)

def direction(s):
    s=np.asarray(s);t=s-ARC;f=np.clip(t,0,E)
    u=np.clip(s-F0,0,EL);a,k,kp=turn(u,EL,1/FILLET)
    h=np.where(s<=ARC,np.pi/2+s,np.where(s<=F0,np.pi/2+ARC+f-E*prim(f/E),np.where(s<=TAIL,ANGLE-a,0)))
    k=np.where(s<=ARC,1.,np.where(s<=F0,1-smooth(f/E),np.where(s<=TAIL,-k,0.)))
    kp=np.where((s>ARC)&(s<=F0),-smoothp(f/E)/E,np.where((s>F0)&(s<=TAIL),-kp,0.))
    return h,k,kp

@lru_cache(maxsize=24)
def rule(n):return np.polynomial.legendre.leggauss(n)
def integral(t,cuts,fun,o):
    t=np.asarray(t,float);g,w=rule(o);ans=np.zeros(t.shape+(2,))
    for a,b in zip(cuts,cuts[1:]):
        h=.5*np.clip(t-a,0,b-a);v=a+h[...,None]*(1+g);ans+=h[...,None]*np.einsum('...kc,k->...c',fun(v),w)
    return ans
SC=(0.,ARC,F0,F0+E,TAIL-E,TAIL)
def section_values(s,o):
    s=np.asarray(s,float)
    def f(t):
        a=direction(t)[0];return np.stack((np.cos(a),np.sin(a)),axis=-1)
    v=integral(s,SC,f,o);v[...,0]+=1-C+np.maximum(0,s-TAIL);return v
@lru_cache(maxsize=24)
def quarter(o):return TAIL-float(section_values(np.asarray(TAIL),o)[0])
def section(s,o):
    # All derivatives are with respect to the single original signed arclength.
    Q=quarter(o);i=np.floor(s.v/Q).astype(int)%4;v=np.mod(s.v,Q)
    r=np.where(i%2,Q-v,v);ds=np.where(i%2,-1.,1.)
    signx=np.where((i==1)|(i==2),-1.,1.);signz=np.where(i>=2,-1.,1.)
    p=section_values(r,o);a,k,kp=direction(r);ca=np.cos(a);sa=np.sin(a)
    tang=(ca,sa);normal=(sa,-ca);parts=[]
    for j,sign in enumerate((signx,signz)):
        pp=unary(s,p[...,j]*sign,ds*tang[j]*sign,-k*normal[j]*sign)
        nn=unary(s,normal[j]*sign,ds*k*tang[j]*sign,(kp*tang[j]-k*k*normal[j])*sign)
        parts.append((pp,nn))
    return parts
MC=(0.,E,L0-E,L0,T)
def alpha(t):
    return turn(t,L0,1/RHO)
def mer(u,o):
    def f(t):
        a=alpha(t)[0];return np.stack((np.cos(a),np.sin(a)),axis=-1)
    v=integral(u.v,MC,f,o);a,k,_=alpha(u.v)
    return unary(u,v[...,0],np.cos(a),-k*np.sin(a)),unary(u,v[...,1],np.sin(a),k*np.cos(a))
@lru_cache(maxsize=24)
def end(o):
    a,b=mer(J(np.asarray(T)),o);return B+float(a.v),float(b.v)
def ref(ch,s,u,o):
    if ch.startswith('cap-'):
        sg=1 if ch.endswith('+') else -1
        return (s,sg*end(o)[0]+0.*s,u)
    (x,nx),(z,nz)=section(s,o)
    if ch=='center':return (x,u,z)
    sg=1 if ch.endswith('+') else -1
    p,d=mer(u,o);return (x+d*nx,sg*(B+p),z+d*nz)

def atanjet(x,y):
    n=x.v*x.v+y.v*y.v;ps=(x.v*y.s-y.v*x.s)/n;pa=(x.v*y.a-y.v*x.a)/n
    ns=2*(x.v*x.s+y.v*y.s);na=2*(x.v*x.a+y.v*y.a)
    return J(np.arctan2(y.v,x.v),ps,pa,(x.v*y.ss-y.v*x.ss-ps*ns)/n,
        (x.a*y.s+x.v*y.sa-y.a*x.s-y.v*x.sa-ps*na)/n,(x.v*y.aa-y.v*x.aa-pa*na)/n)
def phasepars(t,sign):
    v=t/.90;W=.0015+.1785*smooth((v-1/8)/(7/8));amp=4.2*smooth(v)
    if sign<0:amp*=2*smooth((v-1/32)/(1/32))-1
    return W,amp
def local_k(phi,t,sign):
    W,amp=phasepars(t,sign);return amp*betainc(16,16,np.clip((phi+W)/(W/6),0,1))*betainc(16,16,np.clip((W-phi)/(W/6),0,1))
@lru_cache(maxsize=90)
def frame(t,sg,o):
    W,_=phasepars(t,sg);c=np.cos(W);s=np.sin(W);ini=np.array([[c,0,s],[-s,0,c],[0,1,0.]])
    knots=[W,W-W/6,0.,-W+W/6,-W];xx=[];records=[]
    def rhs(p,u):
        A,V,N=u.reshape(3,3);k=local_k(p,t,sg);return np.r_[V,-A+k*N,-k*V]
    state=ini.ravel()
    for h,j in zip(knots,knots[1:]):
        nodes=np.linspace(h,j,2*o+1);sol=solve_ivp(rhs,(h,j),state,t_eval=nodes,atol=3e-14,rtol=6e-13,method='DOP853')
        if not sol.success:raise ArithmeticError(sol.message)
        for p,u in zip(nodes[:-1],sol.y.T[:-1]):
            A,V,N=u.reshape(3,3);records.append([A,V,-A+local_k(p,t,sg)*N]);xx.append(p)
        state=sol.y[:,-1]
    A,V,N=state.reshape(3,3);records.append([A,V,-A]);xx.append(-W)
    return BPoly.from_derivatives(xx[::-1],records[::-1]),A,V
def fold(x,z,t,sign,o):
    D=x+C;u=D*D+z*z;rv=np.sqrt(u.v);r=unary(u,rv,.5/rv,-.25/rv**3);p=atanjet(D,z)
    W,_=phasepars(t,sign);sp,A,V=frame(t,sign,o);pc=np.clip(p.v,-W,W);v=[sp(pc,j) for j in range(3)]
    hi=p.v>=W;lo=p.v<=-W;phi=p.v;cw=np.cos(phi+W);sw=np.sin(phi+W)
    tr=np.stack((np.cos(phi),np.zeros_like(phi),np.sin(phi)),axis=-1);tv=np.stack((-np.sin(phi),np.zeros_like(phi),np.cos(phi)),axis=-1)
    tail=cw[...,None]*A+sw[...,None]*V;dt=-sw[...,None]*A+cw[...,None]*V
    for j,(zero,late) in enumerate(zip((tr,tv,-tr),(tail,dt,-tail))):
        v[j]=np.where(hi[...,None],zero,np.where(lo[...,None],late,v[j]))
    return [r*unary(p,*[k[...,j] for k in v])-(C if j==0 else 0.) for j in range(3)]
def field(ch,s,u,t,o):
    s,u=np.broadcast_arrays(s,u);sh=s.shape;j=J(s.ravel(),s=1.);v=J(u.ravel(),a=1.)
    xyz=ref(ch,j,v,o)
    if t!=0.:
        x,y,z=xyz;P=fold(x,z,t,1,o);M=fold(x,z,t,-1,o);Y=end(o)[0];w=(y+Y)/(2*Y)
        xyz=[w*(p-m)+m+(y if a==1 else 0.) for a,(p,m) in enumerate(zip(P,M))]
    return gather(xyz,s.size).reshape(sh+(6,3))

def cap_samples(idx,o):
    # Interior quadrature through the actual Jordan contour. All narrow boundary portions are
    # additionally sampled in the exact normal collar, independent of the Cartesian mesh.
    N=(800,1600,3200)[idx];ss=(np.arange(N)+.173)*4*quarter(o)/N
    jt=field('round+',ss,np.full_like(ss,T),0.,o);curve=jt[...,0,:][:,(0,2)]
    xlo,zlo=np.min(curve,axis=0);xhi,zhi=np.max(curve,axis=0);rows=[];K=(36,64,100)[idx]
    nxt=np.roll(curve,-1,axis=0)
    for z in np.linspace(zlo,zhi,K+1)[:-1]+(zhi-zlo)*.247/K:
        cross=(curve[:,1]>z)!=(nxt[:,1]>z);a=curve[cross];b=nxt[cross]
        hits=np.sort(a[:,0]+(z-a[:,1])*(b[:,0]-a[:,0])/(b[:,1]-a[:,1]))
        if len(hits)%2:raise ArithmeticError('open Jordan intersections')
        for l,r in zip(hits[::2],hits[1::2]):
            n=max(1,int(np.ceil((r-l)*K/(xhi-xlo))));x=l+(np.arange(n)+.5)*(r-l)/n
            rows.extend(zip(x,np.full_like(x,z)))
    rows.extend([(-C,-1.20),(-.70,1.180),(.70,1.180)])
    return np.array(rows).T
