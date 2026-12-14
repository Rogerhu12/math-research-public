"""Positive-curvature single packet, material arclength, and the three-window real skew period of R873."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from numpy.polynomial.legendre import leggauss

TAU=2*np.pi
BASE=.14
BETA=np.arctan(BASE)
P0,Z0=np.cos(BETA),np.sin(BETA)
WB=np.arccos(1/9)
EPS=.25
WIDTH=(.025,.06,WB+EPS)
WINDOW_CENTERS=(.035,.055,.075)
WINDOW_HALF=.0015
GX,GW=leggauss(16)

def marker(x,width,amp):
    y=x/width
    t=np.maximum(1-y*y,0.)
    return amp*t**4,-8*amp*y*t**3/width,amp*(-8*t**3+48*y*y*t**2)/width**2

def kernel(x):
    return 315/(256*EPS)*np.maximum(1-(x/EPS)**2,0.)**4

KERNEL_COS=float(EPS*np.sum(GW*kernel(EPS*GX)*np.cos(EPS*GX)))

def profile(x,kind):
    x=np.asarray(x)
    if kind<2:
        return marker(x,WIDTH[kind],(1.e-6,2.e-6)[kind])
    shape=x.shape;flat=x.ravel();central=abs(flat)<=WB-EPS;edge=(abs(flat)>WB-EPS)&(abs(flat)<WB+EPS)
    result=np.zeros((len(flat),3));arg=flat[central]
    result[central]=np.stack((.90*KERNEL_COS*np.cos(arg)-.10,-.90*KERNEL_COS*np.sin(arg),-.90*KERNEL_COS*np.cos(arg)),axis=-1)
    x=flat[edge]
    left=np.maximum(-EPS,x-WB);right=np.minimum(EPS,x+WB)
    half=np.maximum(right-left,0.)/2
    v=(left+right)[...,None]/2+half[...,None]*GX
    weight=kernel(v)*half[...,None]*GW
    cos=.90*np.cos(x[...,None]-v);sin=.90*np.sin(x[...,None]-v)
    result[edge]=np.stack((np.sum(weight*(cos-.10),axis=-1),-np.sum(weight*sin,axis=-1),
            -np.sum(weight*cos,axis=-1)+.90*np.sin(WB)*(kernel(x-WB)+kernel(x+WB))),axis=-1)
    return tuple(a.reshape(shape) for a in result.T)

def latitude(x,kind):
    change,fp,fpp=profile(x,kind);f=BASE+change;den=1+f*f
    return np.arctan(f),fp/den,fpp/den-2*f*fp*fp/den**2

def actual_latitude(tau,alpha):
    t=np.mod(tau,TAU);f=BASE+0*t;fp=0*t;fpp=0*t
    for i,c in enumerate((.055,.18,1.98+2.57*alpha)):
        x=(t-c+np.pi)%TAU-np.pi
        a,b,k=profile(x,i);f+=a;fp+=b;fpp+=k
    den=1+f*f
    return np.arctan(f),fp/den,fpp/den-2*f*fp*fp/den**2

class Piece:
    def __init__(self,kind,n):
        self.kind=kind;self.h=w=WIDTH[kind]
        nodes=np.unique(np.r_[np.linspace(-w,w,n+1),[-WB+EPS,WB-EPS] if kind==2 else []])
        def changes(x):
            b,bp,_=latitude(x,kind);z=np.sin(b);p=np.cos(b);v=np.hypot(p,bp);rot=np.exp(1j*x)
            pu=(p*v-P0**2)*rot;pn=(-p*z+P0*Z0-1j*bp)*rot
            return np.stack((v-P0,z*v-Z0*P0,p*p-P0**2,pu.real,pu.imag,pn.real,pn.imag),axis=-1)
        half=np.diff(nodes)/2
        x=(nodes[1:]+nodes[:-1])[:,None]/2+half[:,None]*GX
        inc=half[:,None]*np.einsum("ijk,j->ik",changes(x),GW)
        prim=np.vstack((np.zeros(7),np.cumsum(inc,axis=0)))
        self.total=prim[-1];self.integral=CubicHermiteSpline(nodes,prim,changes(nodes),axis=0)
        arc=P0*(nodes+w)+prim[:,0];b,bp,_=latitude(nodes,kind)
        self.inverse=CubicHermiteSpline(arc,nodes,1/np.hypot(np.cos(b),bp))
        self.arc=arc[-1]

def window(x):
    inside=abs(x)<1;z=np.maximum(1-x*x,1.e-12)
    w=np.where(inside,np.exp(-1/z),0.)
    return w,-2*x*w/z**2

class Window:
    def __init__(self,center,n):
        self.center=center;w=WINDOW_HALF
        self.nodes=v=np.linspace(center-w,center+w,max(16,n//8)+1)
        def integrand(t):
            b,bt,_=latitude(t-.055,0);p=np.cos(b);z=np.sin(b);speed=np.hypot(p,bt)
            u=np.stack((p*np.cos(t),p*np.sin(t),z),axis=-1)
            return (window((t-center)/w)[0]*speed)[...,None]*u
        half=np.diff(v)/2
        x=(v[1:]+v[:-1])[:,None]/2+half[:,None]*GX
        inc=half[:,None]*np.einsum("ijk,j->ik",integrand(x),GW)
        prim=np.vstack((np.zeros(3),np.cumsum(inc,axis=0)))
        self.total=prim[-1]
        self.primitive=CubicHermiteSpline(v,prim,integrand(v),axis=0)
    def integral(self,t):
        return self.primitive(np.clip(t,self.nodes[0],self.nodes[-1]))

@lru_cache(maxsize=1)
def constants():
    pieces=[Piece(i,384) for i in range(3)]
    windows=[Window(c,512) for c in WINDOW_CENTERS]
    lam=P0+sum(a.total[0] for a in pieces)/TAU
    ratio=-pieces[-1].total[5]/pieces[-1].total[3]
    horizontal=0j
    for c,a in zip((.055,.18,1.98),pieces):
        row=a.total
        horizontal+=np.exp(1j*c)*(ratio*(row[3]+1j*row[4])+row[5]+1j*row[6])
    vertical=TAU*(ratio*Z0*P0+P0**2)+sum(ratio*a.total[1]+a.total[2] for a in pieces)
    columns=np.stack([w.total for w in windows],axis=-1)
    v=np.linalg.solve(columns,-np.array([horizontal.real,horizontal.imag,vertical]))
    # Unnormalized windows cancel their normalization in the linear correction.
    # |tau'|<2, |tau''|<100, |bump'|<4, |bump''|<100. This bound is fixed
    # before the evaluator level, material phase, or optimization is chosen.
    d=1.e-10/(1000+abs(ratio)+1.e5/WINDOW_HALF**2*np.sum(abs(v)))
    return lam,ratio,v,d,float(np.linalg.svd(columns,compute_uv=False)[-1])

class Director:
    def __init__(self,n):
        self.pieces=[Piece(i,n) for i in range(3)]
        self.windows=[Window(c,n) for c in WINDOW_CENTERS]
        self.lam,self.ratio,self.coefficients,self.d,sigma=constants()
        self.shift=2.57*P0/self.lam
        self.center=float(self.psi_at_longitude(1.98,0.))
        self.divisions=n
        self.material=dict(lambda_spherical=self.lam,d=self.d,constant_h_over_d=self.ratio,
             window_centers=WINDOW_CENTERS,window_half=WINDOW_HALF,h_over_d_coefficients=self.coefficients.tolist(),
             calibration_minimum_singular=sigma,primitive_mesh=n,single_packet=True,
             material_definition="R873 three disjoint fixed longitude windows and continuum moment integrals; one shared fixed calibration quadrature at every level")

    @staticmethod
    def centers(alpha):return (.055,.18,1.98+2.57*alpha)

    def psi_at_longitude(self,tau,alpha):
        t=np.mod(tau,TAU);a=P0*t
        for c,p in zip(self.centers(alpha),self.pieces):
            a=a+p.integral(np.clip(t-c,-p.h,p.h))[...,0]
        return a/self.lam

    def h_longitude(self,t):
        val=np.full_like(t,self.ratio);der=np.zeros_like(t)
        for c,v in zip(WINDOW_CENTERS,self.coefficients):
            w,wp=window((t-c)/WINDOW_HALF);val+=v*w;der+=v*wp/WINDOW_HALF
        return self.d*val,self.d*der

    def full_period_error(self,alpha):
        d=self.d;h=self.ratio*d
        xy=0j;z=TAU*(h*Z0*P0+d*P0**2)
        for c,p in zip(self.centers(alpha),self.pieces):
            I=p.total
            xy+=np.exp(1j*c)*(h*(I[3]+1j*I[4])+d*(I[5]+1j*I[6]))
            z+=h*I[1]+d*I[2]
        integral=np.array([xy.real,xy.imag,z])
        for window,coef in zip(self.windows,self.coefficients):integral+=d*coef*window.total
        return integral/self.lam

    def values(self,psi,alpha):
        psi=np.asarray(psi);shape=psi.shape;q=np.mod(psi.ravel(),TAU);arc=self.lam*q
        t=arc/P0;extra=0.
        for c,p in zip(self.centers(alpha),self.pieces):
            start=P0*(c-p.h)+extra
            inside=(arc>=start)&(arc<=start+p.arc);after=arc>start+p.arc
            if np.any(inside):
                a=np.clip(arc[inside]-start,0.,p.arc);x=p.inverse(a)
                for _ in range(2):
                    b,bp,_=latitude(x,p.kind)
                    x=np.clip(x-(P0*(x+p.h)+p.integral(x)[:,0]-a)/np.hypot(np.cos(b),bp),-p.h,p.h)
                t[inside]=c+x
            extra+=p.total[0];t[after]=(arc[after]-extra)/P0
        t=np.clip(t,0.,TAU)
        b,bp,bpp=actual_latitude(t,alpha);z=np.sin(b);p=np.cos(b);ell=np.hypot(p,bp)
        lp=bp*(bpp-z*p)/ell;tq=self.lam/ell;tqq=-self.lam**2*lp/ell**3
        bq=bp*tq;bqq=bpp*tq*tq+bp*tqq;d=self.d;h0=self.ratio*d
        xy=(h0*P0**2-d*P0*Z0)*np.expm1(1j*t)/1j;zz=(h0*Z0*P0+d*P0**2)*t
        for c,a in zip(self.centers(alpha),self.pieces):
            I=a.integral(np.clip(t-c,-a.h,a.h))
            xy+=np.exp(1j*c)*(h0*(I[:,3]+1j*I[:,4])+d*(I[:,5]+1j*I[:,6]))
            zz+=h0*I[:,1]+d*I[:,2]
        P=np.stack((xy.real,xy.imag,zz),axis=-1)
        for c,v in zip(self.windows,self.coefficients):P+=d*v*c.integral(t)
        P/=self.lam
        j=np.exp(1j*t);h,ht=self.h_longitude(t)
        v=h*p*ell-d*p*z-1j*d*bp
        vp=h*(-z*bp*ell+p*lp)+ht*p*ell-d*(p*p-z*z)*bp-1j*d*bpp
        dz=h*z*ell+d*p*p;ddz=h*(p*bp*ell+z*lp)+ht*z*ell-2*d*p*z*bp
        Pt=np.stack(((j*v).real,(j*v).imag,dz),axis=-1)/self.lam
        Ptt=np.stack(((j*(1j*v+vp)).real,(j*(1j*v+vp)).imag,ddz),axis=-1)/self.lam
        def shaped(a):return a.reshape(shape+a.shape[1:])
        return tuple(map(shaped,(t,tq,tqq,b,bq,bqq,P,Pt*tq[:,None],Ptt*tq[:,None]**2+Pt*tqq[:,None])))


# Shared formulas receive the calling model and its original dependencies.
def shared_unit_derivatives(t, b, bp, bpp):
    c,z=np.cos(b),np.sin(b)
    er=np.stack((np.cos(t),np.sin(t),0*t),axis=-1)
    et=np.stack((-np.sin(t),np.cos(t),0*t),axis=-1)
    ez=np.zeros_like(er);ez[...,2]=1.
    u=c[...,None]*er+z[...,None]*ez
    B=-z[...,None]*er+c[...,None]*ez
    ut=c[...,None]*et+bp[...,None]*B
    utt=(-c[...,None]*er-2*(z*bp)[...,None]*et
         +bpp[...,None]*B-(bp*bp)[...,None]*u)
    return u,ut,utt


def shared_piece_invert(P0, self, goal):
    i=np.clip(np.searchsorted(self.arc_knots,goal,side="right")-1,0,len(self.nodes)-2)
    a=self.nodes[i];b=self.nodes[i+1]
    s=a+(b-a)*(goal-self.arc_knots[i])/(self.arc_knots[i+1]-self.arc_knots[i])
    for _ in range(40):
        residual=P0*(s+self.h)+self.poly(s)[...,0]-goal
        done=np.abs(residual)<=4.e-15
        if np.all(done):break
        a=np.where(residual<0,s,a);b=np.where(residual>0,s,b)
        test=s-residual/(P0+self.derivative(s)[...,0])
        s=np.where(done,s,np.where((test>a)&(test<b),test,.5*(a+b)))
    return s


def shared_period_blend(t):
    # This fixed free interval follows both narrow markers and precedes
    # the moving broad packet, at every original physical phase.
    a=.245;b=.255;u=np.clip((t-a)/(b-a),0.,1.)
    return (u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2/(b-a),
            60*u*(1-u)*(1-2*u)/(b-a)**2)


def shared_director_original_period_defect(P0, TAU, Z0, self, alpha):
    h=self.ratio*self.d;d=self.d
    xy=0j;z=TAU*(h*Z0*P0+d*P0**2)
    for c,p in zip(self.centers(alpha),self.pieces):
        I=p.total;xy+=np.exp(1j*c)*(h*(I[3]+1j*I[4])+d*(I[5]+1j*I[6]))
        z+=h*I[1]+d*I[2]
    ans=np.array([xy.real,xy.imag,z])
    for c,win in zip(self.coefficients,self.windows):ans+=d*c*win.total
    return ans/self.lam
