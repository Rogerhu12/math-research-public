"""Complete R1193 closed sphere and the prescribed non-F0 comparison metric.

Put this file beside r1193_axial_packet_native.py. Public World methods top,
side,bottom take broadcast pairs (u,phi), u in [0,1], phase t in [0,1].
Face poles are u=0 and side u=0 joins the top. Cartesian finite six jets are
(P,Pu,Pphi,Puu,Puphi,Pphiphi). top_xy supplies regular Cartesian pole jets.
"""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from scipy.special import fresnel
import r1193_axial_packet_native as field

VERTICES=np.array([[-.4,-.196],[.4,-.196],[.4,.196],[0,.75],[-.4,.196]])
TAU=.0005
L=.235
ETA=.025
MARKS=((0.,-.02,.004),(-.18,.04,.006),(.11,.12,.008))
def support(phi):
    phi=np.asarray(phi,float)
    n=np.stack((np.cos(phi),np.sin(phi)),axis=-1)
    T=np.stack((-np.sin(phi),np.cos(phi)),axis=-1)
    v=n@VERTICES.T; w=T@VERTICES.T
    m=v.max(axis=-1,keepdims=True)
    ex=np.exp((v-m)/TAU);p=ex/ex.sum(axis=-1,keepdims=True)
    av=np.sum(p*v,axis=-1);aw=np.sum(p*w,axis=-1)
    cv=v-av[...,None];cw=w-aw[...,None]
    h=.012+m[...,0]+TAU*np.log(ex.sum(axis=-1))
    rho=h-av+np.sum(p*cw*cw,axis=-1)/TAU
    rp=-3*np.sum(p*cv*cw,axis=-1)/TAU+np.sum(p*cw**3,axis=-1)/(TAU**2)
    C=h[...,None]*n+aw[...,None]*T
    return C,rho[...,None]*T,rp[...,None]*T-rho[...,None]*n,n,T
def _meridian(v):
    v=np.asarray(v,float)
    omega=np.pi/(2*(1-ETA))
    c=omega/(2*ETA)
    def quad(z):
        ss,cc=fresnel(np.sqrt(2*c/np.pi)*z)
        return np.sqrt(np.pi/(2*c))*(cc+1j*ss)
    z=np.minimum(v,1-v)
    # B(1-v)=1-B(v); derive the upper half from the same sine/cosine pieces.
    def first(w):
        a=quad(np.minimum(w,ETA))
        e=np.maximum(0.,w-ETA)
        return a+np.exp(1j*omega*ETA/2)*np.expm1(1j*omega*e)/(1j*omega)
    half=first(.5)
    total=half+1j*np.conj(half)
    part=np.where(v<=.5,first(z),total-1j*np.conj(first(z)))
    angle=np.where(z<=ETA,c*z*z,omega*(z-ETA/2))
    gamma=np.where(v<=.5,angle,np.pi/2-angle)
    gp=np.minimum(z/ETA,1)*omega/L
    return L*part.real,L*part.imag,gamma,gp
HS=float(_meridian(1.)[1])
def _v3(xy,z):
    return np.concatenate((xy,np.broadcast_to(z,xy.shape[:-1])[...,None]),axis=-1)
def _dots(a,b):
    return np.sum(a*b,axis=-1)
def gram(J):
    return np.stack((_dots(J[...,1,:],J[...,1,:]),_dots(J[...,1,:],J[...,2,:]),
                     _dots(J[...,2,:],J[...,2,:])),axis=-1)
def _xyjets(x,y,z):
    shape=x.shape
    P=np.stack((x,y,z[0]),axis=-1)
    out=np.zeros(shape+(6,3));out[...,0,:]=P
    out[...,1,0]=1;out[...,2,1]=1
    for j in range(1,6):out[...,j,2]=z[j]
    return out
def floor_xy(x,y):
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    z=[np.zeros(x.shape) for _ in range(6)]
    z[0]-=2*HS
    for cx,cy,rr in MARKS:
        dx=x-cx;dy=y-cy; g=np.maximum(0.,1-(dx*dx+dy*dy)/rr**2)
        h=1.e-9
        z[0]+=h*g**3
        c=-6*h*g*g/rr**2
        z[1]+=c*dx;z[2]+=c*dy
        a=24*h*g/rr**4
        z[3]+=c+a*dx*dx;z[4]+=a*dx*dy;z[5]+=c+a*dy*dy
    return _xyjets(x,y,z)
def compose(J,R,S,RR,RS,SS):
    def first(v):return v[...,0,None]*J[...,1,:]+v[...,1,None]*J[...,2,:]
    def second(v,w):
        return ((v[...,0]*w[...,0])[...,None]*J[...,3,:]+
                (v[...,0]*w[...,1]+v[...,1]*w[...,0])[...,None]*J[...,4,:]+
                (v[...,1]*w[...,1])[...,None]*J[...,5,:])
    return np.stack((J[...,0,:],first(R),first(S),second(R,R)+first(RR),
                     second(R,S)+first(RS),second(S,S)+first(SS)),axis=-2)
def disk_pair(x,y):
    if x==0 and y==0:return 0.,0.
    angle=np.arctan2(y,x)
    def eq(phi):
        C=support(phi)[0]
        return (C[0]*np.sin(angle)-C[1]*np.cos(angle))
    # The radial vector C has positive dot product with n(phi), so these
    # brackets straddle its unique increasing polar angle preimage.
    phi=brentq(eq,angle-np.pi/2,angle+np.pi/2,xtol=1.e-15)
    C=support(phi)[0]
    return float(np.hypot(x,y)/np.linalg.norm(C)),float(phi%(2*np.pi))
class World:
    def __init__(self,subdiv=6,flow_steps=3):
        self.subdiv=int(subdiv);self.flow_steps=int(flow_steps)
        if self.subdiv<1 or self.flow_steps<1:raise ValueError("Positive integration resolution is required")
    def _top(self,x,y,t):
        return field.native(x,y,t,subdiv=self.subdiv,flow_steps=self.flow_steps)
    @lru_cache(maxsize=512)
    def pose(self,t):
        t=float(t)
        C=self._top(0.,field.GRIP_Y,t)[0]
        C0=self._top(0.,field.GRIP_Y,0.)[0] if t!=0 else C
        slope=field.K*np.cos(np.pi*(1-t))
        delta=np.arctan(-field.K)-np.arctan(slope)
        cs=np.cos(delta);sn=np.sin(delta)
        rot=np.array([[1.,0.,0.],[0.,cs,-sn],[0.,sn,cs]])
        return rot,C0-rot@C
    def register(self,J,t):
        rot,b=self.pose(float(t))
        out=J@rot.T
        out[...,0,:]+=b
        return out
    def top_xy(self,x,y,t):return self.register(self._top(x,y,t),t)
    def bottom_xy(self,x,y,t):return self.register(floor_xy(x,y),t)
    def _face(self,u,phi,t,top):
        u,phi=np.broadcast_arrays(np.asarray(u,float),np.asarray(phi,float))
        C,Cp,Cpp,_,_=support(phi);v=u[...,None]
        xy=v*C
        J=self._top(xy[...,0],xy[...,1],t) if top else floor_xy(xy[...,0],xy[...,1])
        return compose(J,C,v*Cp,np.zeros_like(C),Cp,v*Cpp)
    def top(self,u,phi,t):return self.register(self._face(u,phi,t,True),t)
    def bottom(self,u,phi,t):return self.register(self._face(u,phi,t,False),t)
    def _side(self,u,phi,upper=None):
        u,phi=np.broadcast_arrays(np.asarray(u,float),np.asarray(phi,float))
        C,Cp,Cpp,n,T=support(phi)
        up=(u<=.5) if upper is None else np.broadcast_to(upper,u.shape)
        sign=np.where(up,1.,-1.)
        q,h,g,gp=_meridian(np.where(up,2*u,2*(1-u)))
        speed=2*L
        qr=sign*speed*np.cos(g)
        return np.stack((_v3(C+q[...,None]*n,np.where(up,-h,-2*HS+h)),
                         _v3(qr[...,None]*n,-speed*np.sin(g)),
                         _v3(Cp+q[...,None]*T,0.),
                         _v3((-(speed**2)*np.sin(g)*gp)[...,None]*n,-sign*speed**2*np.cos(g)*gp),
                         _v3(qr[...,None]*T,0.),_v3(Cpp-q[...,None]*n,0.)),axis=-2)
    def side(self,u,phi,t):return self.register(self._side(u,phi),t)
    def read(self,chart,u,phi,t):return getattr(self,chart)(u,phi,t)
    def target(self,chart,u,phi):
        if chart=="side":return gram(self._side(u,phi))
        if chart=="bottom":return gram(self._face(u,phi,0.,False))
        if chart!="top":raise ValueError(chart)
        u,phi=np.broadcast_arrays(np.asarray(u,float),np.asarray(phi,float))
        C,Cp,_,_,_=support(phi)
        xy=u[...,None]*C;S=u[...,None]*Cp
        d=field.target_xy(xy[...,0],xy[...,1])[...,2]
        def inner(v,w):return v[...,0]*w[...,0]+d*v[...,1]*w[...,1]
        return np.stack((inner(C,C),inner(C,S),inner(S,S)),axis=-1)
    def target_cartesian(self,chart,x,y):
        if chart=="top":return field.target_xy(x,y)
        if chart=="bottom":return gram(floor_xy(x,y))
        raise ValueError(chart)
    def grip_pair(self,t):
        return self.top_xy(np.array([-.13999,.13999]),np.full(2,field.GRIP_Y),t)[:,0,:]
    def tip(self,t):return self.bottom_xy(0.,.75,t)[0]
    def landmark_parameters(self):
        out={f"floor-{i}":("bottom",*disk_pair(x,y)) for i,(x,y,_) in enumerate(MARKS)}
        out["tip"]=("bottom",*disk_pair(0.,.75))
        out["grip-center"]=("top",*disk_pair(0.,field.GRIP_Y))
        return out
    def joins(self,phi,t):
        phi=np.asarray(phi,float);C,Cp,Cpp,n,T=support(phi)
        zero=np.zeros_like(C)
        res={}
        for key,top,u,du in (("top-side",True,0.,2*L),("bottom-side",False,1.,-2*L)):
            J=self._top(C[...,0],C[...,1],t) if top else floor_xy(C[...,0],C[...,1])
            face=self.register(compose(J,n,Cp,zero,T,Cpp),t)
            side=self.side(np.full(phi.shape,u),phi,t).copy()
            side[...,1,:]/=du;side[...,3,:]/=du*du;side[...,4,:]/=du
            res[key]=np.max(np.linalg.norm(face-side,axis=-1).reshape((-1,6)),axis=0).tolist()
        u=np.full(phi.shape,.5)
        A=self.register(self._side(u,phi,True),t);B=self.register(self._side(u,phi,False),t)
        res["equator"]=np.max(np.linalg.norm(A-B,axis=-1).reshape((-1,6)),axis=0).tolist()
        return res
