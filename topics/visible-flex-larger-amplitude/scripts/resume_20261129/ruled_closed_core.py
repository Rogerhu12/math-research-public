"""R834 analytic director and primitive, fixed metric, angular arclength and C2 jets."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from numpy.polynomial.legendre import leggauss


BETA=.10
D=1.e-7
P0=np.cos(BETA)
Z0=np.sin(BETA)
TAU=2*np.pi
GQ,GW=leggauss(12)
DEN=.02*(256/315) # integral over [-.02,.02] of (1-(v/.02)^2)^4


def convolved(x):
    w=.78;eps=.02;x=np.asarray(x)
    lo=np.maximum(-eps,x-w);hi=np.minimum(eps,x+w)
    half=.5*np.maximum(hi-lo,0.)
    v=.5*(hi+lo)[...,None]+half[...,None]*GQ
    ker=(1-(v/eps)**2)**4*half[...,None]*GW/DEN
    arg=(x[...,None]-v)*np.pi/w
    return np.stack((.5*np.sum(ker*(1+np.cos(arg)),axis=-1),
           -.5*np.pi/w*np.sum(ker*np.sin(arg),axis=-1),
           -.5*(np.pi/w)**2*np.sum(ker*np.cos(arg),axis=-1)),axis=-1)


NORM=float(convolved(np.array([0.]))[0,0])


def profile(x,kind):
    if kind==2:
        z=.50*convolved(x)/NORM
        return z[...,0],z[...,1],z[...,2]
    width,amp=((.025,1e-5),(.06,2e-5))[kind]
    u=x/width;z=np.maximum(1-u*u,0.)
    return amp*z**4,-8*amp*u*z**3/width,amp*(-8*z**3+48*u*u*z**2)/width**2


class Piece:
    def __init__(self,kind,divisions):
        self.kind=kind;self.h=(.025,.06,.80)[kind];w=self.h
        grid=np.unique(np.r_[np.linspace(-w,w,divisions+1),(-.76,.76) if kind==2 else (-w,w)])
        self.grid=grid
        def changes(x):
            b,bp,bpp=profile(x,kind);z=np.sin(BETA+b);p=np.cos(BETA+b);l=np.hypot(p,bp)
            j=np.exp(1j*x)
            return np.stack((l-P0,z*l-Z0*P0,p*p-P0**2,
                       ((p*l-P0**2)*j).real,((p*l-P0**2)*j).imag,
                       (((-p*z+P0*Z0)-1j*bp)*j).real,(((-p*z+P0*Z0)-1j*bp)*j).imag),axis=-1)
        half=np.diff(grid)/2;m=(grid[1:]+grid[:-1])/2
        v=m[:,None]+half[:,None]*GQ
        inc=half[:,None]*np.einsum("ijk,j->ik",changes(v),GW)
        primitive=np.vstack((np.zeros(7),np.cumsum(inc,axis=0)));self.total=primitive[-1]
        self.integral=CubicHermiteSpline(grid,primitive,changes(grid),axis=0)
        arc=P0*(grid+w)+primitive[:,0]
        a,ap,app=profile(grid,kind);dl=np.hypot(np.cos(BETA+a),ap)
        self.inverse=CubicHermiteSpline(arc,grid,1/dl);self.arc=arc[-1]


class Director:
    def __init__(self,divisions):
        self.pieces=[Piece(i,divisions) for i in range(3)]
        total=sum(p.total for p in self.pieces)
        self.lam=P0+total[0]/np.pi
        v=Z0*P0+total[1]/np.pi;n=P0*P0+total[2]/np.pi
        self.h=-D*n/v
        self.divisions=divisions
        self.material=dict(lambda_spherical=self.lam,h=self.h,d=D,
                          analytic_recipe="R834 broad disjoint latitude profile; arclength, h and P quadrature",
                          primitive_mesh=divisions)

    def centers(self,alpha):
        return (.055,.18,1.10+1.20*alpha)

    def psi_at_longitude(self,tau,alpha):
        t=np.mod(tau,TAU);a=P0*t
        for shift in (0.,np.pi):
            for c,p in zip(self.centers(alpha),self.pieces):
                delta=t-c-shift
                a=a+p.integral(np.clip(delta,-p.h,p.h))[...,0]
        return a/self.lam

    def values(self,psi,alpha):
        psi=np.asarray(psi);shape=psi.shape;q=np.mod(psi.ravel(),TAU);arc=self.lam*q
        t=arc/P0;extra=0.
        for half in (0.,np.pi):
            for center,p in zip(self.centers(alpha),self.pieces):
                c=center+half;start=P0*(c-p.h)+extra
                inside=(arc>=start)&(arc<=start+p.arc);after=arc>start+p.arc
                if np.any(inside):
                    a=np.clip(arc[inside]-start,0.,p.arc);loc=p.inverse(a)
                    for j in range(2):
                        beta,bp,_=profile(loc,p.kind)
                        value=P0*(loc+p.h)+p.integral(loc)[:,0]
                        loc=np.clip(loc-(value-a)/np.hypot(np.cos(BETA+beta),bp),-p.h,p.h)
                    t[inside]=c+loc
                extra+=p.total[0];t[after]=(arc[after]-extra)/P0
        t=np.clip(t,0.,TAU)
        beta=t*0+BETA;bp=0*t;bpp=0*t
        hz=self.h;d=D
        baseline=hz*P0*P0-d*P0*Z0
        xy=baseline*np.expm1(1j*t)/1j;zz=(hz*Z0*P0+d*P0**2)*t
        for half in (0.,np.pi):
            for c0,p in zip(self.centers(alpha),self.pieces):
                c=c0+half;delta=t-c;I=p.integral(np.clip(delta,-p.h,p.h))
                xy+=np.exp(1j*c)*(hz*(I[:,3]+1j*I[:,4])+d*(I[:,5]+1j*I[:,6]))
                zz+=hz*I[:,1]+d*I[:,2]
                inside=abs(delta)<p.h
                if np.any(inside):
                    b,u,w=profile(delta[inside],p.kind);beta[inside]+=b;bp[inside]+=u;bpp[inside]+=w
        z=np.sin(beta);p=np.cos(beta);l=np.hypot(p,bp);lp=bp*(bpp-z*p)/l
        tq=self.lam/l;tqq=-self.lam**2*lp/l**3
        bq=bp*tq;bqq=bpp*tq**2+bp*tqq
        P=np.stack((xy.real,xy.imag,zz),axis=-1)/self.lam
        j=np.exp(1j*t);v=(hz*p*l-d*p*z)-1j*d*bp
        vd=hz*(-z*bp*l+p*lp)-d*(p*p-z*z)*bp-1j*d*bpp
        dz=hz*z*l+d*p*p;ddz=hz*(p*bp*l+z*lp)-2*d*p*z*bp
        Pt=np.stack(((j*v).real,(j*v).imag,dz),axis=-1)/self.lam
        Ptt=np.stack(((j*(1j*v+vd)).real,(j*(1j*v+vd)).imag,ddz),axis=-1)/self.lam
        Pq=Pt*tq[:,None];Pqq=Ptt*tq[:,None]**2+Pt*tqq[:,None]
        def shaped(v):return v.reshape(shape+v.shape[1:])
        return tuple(map(shaped,(t,tq,tqq,beta,bq,bqq,P,Pq,Pqq)))


# Shared formulas receive the calling model and its original dependencies.
def shared_latitude(director, t, alpha):
    angle=np.mod(t,2*np.pi)
    b=np.full_like(angle,director.BETA);der=np.zeros_like(b)
    for half in (0.,np.pi):
        for kind,(c,w) in enumerate(zip((.055,.18,1.10+1.20*alpha),(.025,.06,.80))):
            d=angle-(c+half);active=abs(d)<w
            if np.any(active):
                v,p,_=director.profile(d[active],kind)
                b[active]+=v;der[active]+=p
    return b,der


def shared_sector(dot, latitude, F, n, delta, alpha, height):
    Y=F+delta*n
    R=np.hypot(Y[...,0],Y[...,1])
    if np.min(R)<1.e-10:
        raise ArithmeticError("actual offset reaches the cylindrical axis")
    er=np.stack((Y[...,0]/R,Y[...,1]/R,np.zeros_like(R)),axis=-1)
    et=np.stack((-er[...,1],er[...,0],er[...,2]),axis=-1)
    b,bp=latitude(np.arctan2(Y[...,1],Y[...,0]),alpha)
    h=np.tan(b);hp=(1+h*h)*bp
    x=R-1.5*np.cos(b)
    y=Y[...,2]-height+.235-R*h
    A=x*(dot(n,er)+h*n[...,2]);B=y*n[...,2]
    return er,et,b,bp,h,hp,x,y,R,A,B


def shared_direction_value(dot, er, h, x, y, n, lam):
    X=x[...,None]*er
    X[...,2]+=h*x+lam*y
    size=np.linalg.norm(X,axis=-1)
    if np.min(size)<1.e-12:
        raise ArithmeticError("actual R857 offset flow vanishes")
    unit=X/size[...,None]
    return dot(n,unit),unit,size


def shared_combine(left, right):
    if left is None:return right
    for k,items in right["weights"].items():
        for label,item in items.items():
            if item["value"]<left["weights"][k][label]["value"]:left["weights"][k][label]=item
    left["strict_lower"]=max(left["strict_lower"],right["strict_lower"])
    U=[x for x in (left["strict_upper"],right["strict_upper"]) if x is not None]
    left["strict_upper"]=min(U) if U else None
    left["zero_B_nonpositive_A"]+=right["zero_B_nonpositive_A"]
    left["evaluated_signed_points"]+=right["evaluated_signed_points"]
    return left
