"""R811 real material Hamilton characteristics and the physical, periodic C2 field."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicSpline, make_interp_spline
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.chebyshev import chebval, chebder
import r807_longitude_locked_normal_graph as guide

P=guide.P
A=guide.A
PI=np.pi
WAVE=2*PI/P
CUT=-np.cos(.10)


def keys(m,k,family):
    return [(i,h,0,0,0) for i in range(m+1) for h in range(k+1)]


def free(axes):
    a=np.asarray(axes)
    return np.column_stack((np.ones(len(a),bool),a[:,1]==0,(a[:,1]==0)&(a[:,0]>0)))


def ramp(y):
    z=np.clip(y,0.,1.)
    return (z**4*(35.+z*(-84.+z*(70.-20.*z))),
            140*z**3*(1-z)**3,420*z*z*(1-z)**2*(1-2*z))


def side(x):
    r=(x+P/2)%P-P/2
    g,g1,g2=ramp((np.abs(r)-.248)/.16)
    return g,g1*np.sign(r)/.16,g2/.16**2


def angular(u):
    return ramp((u-CUT)/.20)


def multiply(a,b):
    v,x,xx,u,xu=a
    w,y,yy,t,yt=b
    return v*w,x*w+v*y,xx*w+2*x*y+v*yy,u*w+v*t,xu*w+x*t+u*y+v*yt


def window(x,u):
    s,sx,sxx=side(x)
    g,gu,_=angular(u);gu=gu/.20
    return 1-(1-s)*(1-g),sx*(1-g),sxx*(1-g),(1-s)*gu,-sx*gu


def trace_basis(x,order,odd=False):
    n=WAVE*np.arange(order)
    arg=x[...,None]*n
    co,si=np.cos(arg),np.sin(arg)
    return (si if odd else co,n*(co if odd else -si))


class Control:
    def __init__(self,words,spec,family,phase):
        self.c=np.asarray(words).reshape(spec["s_modes"]+1,spec["v_modes"]+1,3)
        self.family=family;self.phase=phase
        self.order=self.c.shape[0]
        self.n=WAVE*np.arange(self.order)
        self.hu=chebder(self.c[:,:,0],axis=1)
        self.root=0.;self.left=0.
        z,w=leggauss(spec["shoot_order"]);self.nodes=z;self.weights=w
        for _ in range(6):
            integral,slope=self.head(0.)
            if abs(slope)<1e-7:raise FloatingPointError("singular right outer witness shooting")
            self.root-=(integral-2*A)/slope
        self.right_error=self.head(0.)[0]-2*A
        self.left=A-self.head(P/2)[0]-self.radial(np.asarray(P/2))[0]

    def values(self,x,u,response=False):
        x,u=np.broadcast_arrays(np.asarray(x),np.asarray(u))
        cu=np.moveaxis(chebval(u,self.c[:,:,0].T),0,-1)
        du=np.moveaxis(chebval(u,self.hu.T),0,-1)
        arg=x[...,None]*self.n;co=np.cos(arg);si=np.sin(arg)
        base=(np.sum(co*cu,axis=-1),np.sum(-self.n*si*cu,axis=-1),
              np.sum(-self.n**2*co*cu,axis=-1),np.sum(co*du,axis=-1),
              np.sum(-self.n*si*du,axis=-1))
        if self.family=="cartesian-traces":
            # Cartesian vertical profiles with additional freedom near both parabolic latitudes.
            l=1+.65*(1-u*u)**2;l1=-2.6*u*(1-u*u)
            base=multiply(base,(l,0.,0.,l1,0.))
        if self.family=="polar-traces":
            l=1.25-.40*np.cos(WAVE*x)
            base=multiply(base,(l,.40*WAVE*np.sin(WAVE*x),.40*WAVE**2*np.cos(WAVE*x),0.,0.))
        # Symmetric copies of the proved spatial R811 trial, on .50<|x|<.65.
        r=(x+P/2)%P-P/2;y=(np.abs(r)-.575)/.075
        den=1-y*y;active=den>1e-7;d=np.where(active,den,1.)
        b=np.where(active,np.exp(1.-1./d),0.);by=b*(-2*y/d**2)
        byy=b*((-2*y/d**2)**2-2/d**2-8*y*y/d**3)
        eps=.00015*np.sin(self.phase)**2
        f=eps*b;fx=eps*by*np.sign(r)/.075;fxx=eps*byy/.075**2
        base=tuple(q+e for q,e in zip(base,(f*u,fx*u,fxx*u,f,fx)))
        val=multiply(base,window(x,u))
        co=np.cos(WAVE*x);si=np.sin(WAVE*x)
        h,hp,_=angular(u)
        q=((1+co)/2,-.5*WAVE*si,-.5*WAVE**2*co)
        fix=(q[0]*h,q[1]*h,q[2]*h,q[0]*hp/.20,q[1]*hp/.20)
        if response:return val,fix
        return tuple(z+self.root*w for z,w in zip(val,fix))

    def head(self,x):
        u=self.nodes
        val,fix=self.values(np.full_like(u,x),u,True)
        H=val[0]+self.root*fix[0];Hu=val[3]+self.root*fix[3]
        m=1-u*u;K=3*u*H-m*Hu;Kc=3*u*fix[0]-m*fix[3]
        rad=A*A-2*A*u*K-m*K*K
        if np.min(rad)<=0:raise FloatingPointError("nonpositive head shooting radical")
        r=np.sqrt(rad)
        return float(self.weights@r),float(self.weights@(-(A*u+m*K)*Kc/r))

    def radial(self,s):
        sm,sx,_=side(s);base,db=trace_basis(s,self.order)
        b=base@self.c[:,0,1];bx=db@self.c[:,0,1]
        c=.5*(1-np.cos(WAVE*s));cx=.5*WAVE*np.sin(WAVE*s)
        return -A+sm*(b+self.left*c),sx*(b+self.left*c)+sm*(bx+self.left*cx)

    def initial(self,s):
        sm,sx,_=side(s);base,db=trace_basis(s,self.order,True)
        q=base@self.c[:,0,2];qs=db@self.c[:,0,2]
        x=s+sm*q;xs=1+sx*q+sm*qs
        B,Bs=self.radial(s)
        if np.min(xs)<=.02:raise FloatingPointError("folded initial longitude")
        return np.stack((x,B,Bs/xs),axis=-1)


@lru_cache(maxsize=48)
def bank(t,n):
    cuts=guide.ref.table(float(t),24)[1][:,2]
    special=np.r_[0.,.248,.408,P/2,P-.408,P-.248,P]
    cuts=np.unique(np.clip(np.r_[np.linspace(0.,P,n+1),cuts,special],0.,P))
    cuts=cuts[np.r_[True,np.diff(cuts)>2e-10]]
    cuts[-1]=P
    center,tan,nor,k,ks,_=guide.station(cuts,t)
    # Periodic physical curve for training geometry only. Independent field uses true guide.station.
    w=np.column_stack((center[:,:2],k));w[-1]=w[0]
    return CubicSpline(cuts,w,axis=0,bc_type="periodic"),cuts


def rhs(ctrl,curve,u,state,radial_margin=None):
    x,B,p=state.T
    k=curve(x)[:,2];ks=curve(x,1)[:,2]
    H,b,bx,Hu,Hxu=ctrl.values(x,u)
    m=1-u*u;K=3*u*H-m*Hu;Kx=3*u*b-m*Hxu
    zv=A*u+m*K;J=1+k*B;Jx=ks*B+k*p
    E=J*J+m**3*b*b;D=E+p*p
    C=A*A-2*A*u*K-m*K*K;L=J*J*C+A*A*m*m*b*b
    if radial_margin is not None:
        radial_margin[:]=np.minimum(radial_margin,(J.min(),L.min()))
    if np.min(J)<=.03 or np.min(L)<=0 or not np.isfinite(L).all():
        raise FloatingPointError("characteristic left its positive J or radical domain")
    S=np.sqrt(D*L);G=(-p*b*m*zv+S)/E
    gp=(-b*m*zv+p*np.sqrt(L/D))/E
    Ex=2*J*Jx+2*m**3*b*bx
    Lx=2*J*Jx*C-2*J*J*(A*u+m*K)*Kx+2*A*A*m*m*b*bx
    pd=(-p*m*(bx*zv+b*m*Kx)+.5*S*(Ex/D+Lx/L)-G*Ex)/E
    return np.stack((-gp,G-p*gp,pd),axis=-1)


def data(ctrl,spec,n,steps):
    curve,_=bank(ctrl.phase,spec["geometry_nodes"])
    s=np.linspace(0,P,n+1)
    cuts=guide.ref.table(float(ctrl.phase),24)[1][:,2]
    special=np.r_[0.,.248,.408,P/2,P-.408,P-.248,P]
    cuts=np.unique(np.clip(np.r_[s,cuts,special],0.,P))
    cuts=cuts[np.r_[True,np.diff(cuts)>1e-8]]
    cuts[-1]=P;s=cuts
    ugrid=np.unique(np.r_[np.linspace(-1.,1.,steps+1),CUT,CUT+.20,0.])
    y=ctrl.initial(s);margins=np.array([np.inf,np.inf])
    seq=[]
    def record(u,y):
        x,B,p=y.T;H=ctrl.values(x,u)[0]
        seq.append(np.stack((x-s,B-A*u,H,p),axis=-1))
    record(ugrid[0],y)
    for lo,hi in zip(ugrid[:-1],ugrid[1:]):
        h=hi-lo;mid=(hi+lo)*.5
        f=rhs(ctrl,curve,lo,y,margins)
        g=rhs(ctrl,curve,mid,y+.5*h*f,margins)
        k=rhs(ctrl,curve,mid,y+.5*h*g,margins)
        w=rhs(ctrl,curve,hi,y+h*k,margins)
        y=y+(h/6)*(f+2*g+2*k+w)
        record(hi,y)
    val=np.stack(seq,axis=1)
    # Force equality of duplicate material endpoints at roundoff only.
    val[-1]=val[0]
    return s,ugrid,val,margins


class Field:
    def __init__(self,words,spec,family,t,verify):
        self.ctrl=Control(words,spec,family,t)
        n=spec["audit_nodes" if verify else "nodes"]
        steps=spec["audit_steps" if verify else "steps"]
        s,u,val,self.margins=data(self.ctrl,spec,n,steps)
        self.curve=bank(float(t),spec["geometry_nodes"])[0]
        self.t=t
        self.ss=make_interp_spline(s,val,k=5,axis=0,bc_type="periodic")
        self.us=make_interp_spline(u,np.eye(len(u)),k=5,axis=0)
        self.base_error=val[np.abs(s[:,None]-np.array([0.,P/2])).argmin(axis=0),-1,1]
        # Every reconstruction is a single periodic C2 material field. The two
        # true outer marker defects before its tiny smooth correction stay visible.
        self.raw_witness=np.array(self.base_error,copy=True)

    def interpolation(self,s,u):
        s,u=np.broadcast_arrays(np.asarray(s),np.asarray(u))
        shp=s.shape;s=s.ravel();u=u.ravel()
        unique,si=np.unique(s%P,return_inverse=True)
        uq,ui=np.unique(u,return_inverse=True)
        sj=[self.ss(unique,nu=k) for k in (0,1,2)]
        uj=[self.us(uq,nu=k) for k in (0,1,2)]
        def combine(a,b):
            return np.einsum("ijk,ij->ik",sj[a][si],uj[b][ui],optimize=False)
        entries=np.stack([combine(i,k) for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=-2)
        return entries.reshape(shp+(6,4))

    def physical(self,s,v,actual=True,details=False):
        s,v=np.broadcast_arrays(np.asarray(s),np.asarray(v))
        shape=s.shape;s=s.ravel();v=v.ravel();u=np.cos(v);sn=np.sin(v);m=1-u*u
        er=self.interpolation(s,u)
        # C2 cutoff at the exact grip boundary. This only removes interpolation
        # leakage; its derivatives enter the actual output jet and metric costs.
        g,gx,gxx=side_tiny(s);h,hu,huu=ramp((u-CUT)/.012)
        hu=hu/.012;huu=huu/.012**2
        W=np.stack((1-(1-g)*(1-h),gx*(1-h),(1-g)*hu,gxx*(1-h),-gx*hu,(1-g)*huu),axis=1)
        q=product(W[:,:,None],er)
        w=.5*(1+np.cos(WAVE*s));ws=-.5*WAVE*np.sin(WAVE*s);wss=-.5*WAVE**2*np.cos(WAVE*s)
        e0,e1=self.raw_witness
        q0=e1+(e0-e1)*w;q1=(e0-e1)*ws;q2=(e0-e1)*wss
        c,cu,cuu=ramp((u-.20)/.80)
        cc=np.stack((q0*c,q1*c,q0*cu/.8,q2*c,q1*cu/.8,q0*cuu/.8**2),axis=1)
        q[:,:,1]-=cc
        X,B,H,p=np.moveaxis(q,-1,0)
        x=s+X[:,0];X[:,1]+=1.;B[:,0]+=A*u;B[:,2]+=A
        # Z=sin(v)*(a+(1-u^2)H). First form the u derivatives before changing to v.
        M=np.stack((m,0*m,-2*u,0*m,0*m,-2+0*m),axis=1)
        C=product(M,H);C[:,0]+=A
        if actual:
            center,T,N,kap,ks,_=guide.station(x,self.t)
        else:
            point=self.curve(x);d=self.curve(x,1);kp=self.curve(x,2)
            center=np.column_stack((point[:,:2],np.zeros(len(x))))
            T=np.column_stack((d[:,:2],np.zeros(len(x))))
            T/=np.linalg.norm(T,axis=1)[:,None]
            N=T[:,[1,0,2]]*np.array([1.,-1.,1.])
            kap=point[:,2];ks=d[:,2]
        J=1+kap*B[:,0];col=lambda a:a[:,None]
        def dpos(i):return col(J*X[:,i])*T+col(B[:,i])*N
        def d2pos(i,k,h):
            ta=J*X[:,h]+ks*B[:,0]*X[:,i]*X[:,k]+kap*(B[:,i]*X[:,k]+B[:,k]*X[:,i])
            no=B[:,h]-kap*J*X[:,i]*X[:,k]
            return col(ta)*T+col(no)*N
        base=center+col(B[:,0])*N
        ys=dpos(1);yu=dpos(2);yss=d2pos(1,1,3);ysu=d2pos(1,2,4);yuu=d2pos(2,2,5)
        V=-col(sn)*yu;SV=-col(sn)*ysu;VV=col(m)*yuu-col(u)*yu
        base[:,2]=sn*C[:,0];ys[:,2]=sn*C[:,1];V[:,2]=u*C[:,0]-m*C[:,2]
        yss[:,2]=sn*C[:,3];SV[:,2]=u*C[:,1]-m*C[:,4]
        VV[:,2]=sn*(-C[:,0]-3*u*C[:,2]+m*C[:,5])
        out=np.stack((base,ys,V,yss,SV,VV),axis=1).reshape(shape+(6,3))
        if not details:return out
        D=J*J+p[:,0]**2+m**3*self.ctrl.values(x,u)[1]**2
        target=1+A*initial_k(s)*u
        info=dict(flow=X[:,1],J=J,radical=np.full(len(s),self.margins[1]),
                  p_compat=B[:,1]-p[:,0]*X[:,1],scalar=X[:,1]*np.sqrt(D)/target-1,
                  raw_witness=np.full(len(s),np.max(np.abs(self.raw_witness))),
                  shoot=np.full(len(s),abs(self.ctrl.right_error)),radius=np.hypot(B[:,0],sn*C[:,0]))
        return out,{k:z.reshape(shape) for k,z in info.items()}


def side_tiny(x):
    r=(x+P/2)%P-P/2
    z,d,dd=ramp((np.abs(r)-.248)/.012)
    return z,d*np.sign(r)/.012,dd/.012**2


def product(a,b):
    z,x,u,xx,xu,uu=np.moveaxis(a,1,0)
    w,y,v,yy,yv,vv=np.moveaxis(b,1,0)
    return np.stack((z*w,x*w+z*y,u*w+z*v,xx*w+2*x*y+z*yy,
                     xu*w+x*v+u*y+z*yv,uu*w+2*u*v+z*vv),axis=1)


@lru_cache(maxsize=48)
def _initial_k(n,words):
    unique,ii=np.unique(np.frombuffer(words,dtype="<f8"),return_inverse=True)
    return guide.station(unique,0.)[3][ii]


def initial_k(s):
    return _initial_k(len(s),np.asarray(s,dtype="<f8").tobytes())


@lru_cache(maxsize=12)
def _cached(t,shape,cbytes,ps,family):
    import json
    c=np.frombuffer(cbytes,dtype="<f8").reshape(shape)
    return Field(c,json.loads(ps),family,t,True)


def actual(s,v,t,words,spec,family,details=False):
    import json
    c=np.asarray(words,dtype="<f8")
    if float(t)==0. and not np.any(c):
        s,v=np.broadcast_arrays(np.asarray(s),np.asarray(v))
        jet=guide.ref.chart_jet(s,v,0.,24)
        if not details:return jet
        zz=np.zeros(s.shape);J=1+A*initial_k(s.ravel()).reshape(s.shape)*np.cos(v)
        return jet,dict(flow=zz+1,J=J,radical=A*A*J*J,p_compat=zz,scalar=zz,
                        raw_witness=zz,shoot=zz,radius=zz+A)
    return _cached(float(t),c.shape,c.tobytes(),json.dumps(spec,sort_keys=True),family).physical(s,v,True,details)
