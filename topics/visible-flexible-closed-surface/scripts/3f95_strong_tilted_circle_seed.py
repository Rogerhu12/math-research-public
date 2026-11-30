"""Exact-input evaluations for the armless pair of turning-circular disks and common rim."""
from fractions import Fraction
from pathlib import Path
import json
import hashlib
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import comb

UPPER=.36
LOWER=.12
L=.85
Y=.15
END=2.
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
ga,gw=leggauss(32)


def turn(a):
    return np.pi/2*a*a*(3-2*a)


def arc(a,fun):
    a=np.asarray(a)
    return L*a/2*np.sum(gw*fun(turn(a[...,None]*(ga+1)/2)),axis=-1)


HEIGHT=Y+arc(1.,np.sin)
WAIST=1+arc(1.,np.cos)


def profile(r,B):
    x=r*r
    return B*(1-x)**3,-6*B*r*(1-x)**2,-6*B*((1-x)**2-4*x*(1-x))


def rotate(v,angle,axis):
    c=np.cos(angle);s=np.sin(angle)
    a,b,d=np.moveaxis(v,-1,0)
    if axis=='x':out=(a,b*c-d*s,b*s+d*c)
    else:out=(a*c-b*s,a*s+b*c,d)
    return np.stack(np.broadcast_arrays(*out),axis=-1)


def paired(x,u,B=None,lower=False,phase=0.):
    """All six physical Cartesian jets, pairwise on broadcastable arrays."""
    B=(LOWER if lower else UPPER) if B is None else B
    s,u=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(u,dtype=float))
    if np.min(s)<-1e-13 or np.max(s)>END+1e-13:
        raise ValueError('outside closed half')
    r=np.minimum(s,1.)
    v=u if lower else u-phase
    c=np.cos(v);sn=np.sin(v);zero=0.*c
    e=np.stack([c,sn,zero],axis=-1)
    et=np.stack([-sn,c,zero],axis=-1)
    J=np.stack([zero,zero,sn],axis=-1)
    Jt=np.stack([zero,zero,c],axis=-1)
    J2=np.stack([zero,-sn,zero],axis=-1)
    b,bp,bpp=profile(r,B)
    d=r[...,None]
    one=lambda x:x[...,None]
    table=[d*e,e+one(r*bp)*J,d*et,one(2*bp+r*bpp)*J+one(r*bp**2)*J2,et+one(r*bp)*Jt,-d*e]
    a=np.clip((s-1)/L,0,1);at=turn(a)
    tprime=3*np.pi*a*(1-a)/L
    rr=1+arc(a,np.cos)
    zz=HEIGHT-arc(a,np.sin)-np.maximum(s-1-L,0.)
    cx,sx=np.cos(u),np.sin(u)
    def rot_hor(x,y,z):
        return np.stack(np.broadcast_arrays(x*cx-y*sx,x*sx+y*cx,z),axis=-1)
    co,si=np.cos(at),np.sin(at)
    # Exact vertical cylinder following the rounded return.
    co=np.where(s>=1+L,0.,co)
    si=np.where(s>=1+L,1.,si)
    rim=[rot_hor(rr,zero,zz),rot_hor(co,zero,-si),rot_hor(zero,rr,zero),
         rot_hor(-si*tprime,zero,-co*tprime),rot_hor(zero,co,zero),rot_hor(-rr,zero,zero)]
    result=[]
    for j,T in enumerate(table):
        H=rotate(T,b,'x')
        if j==0: H[...,2]+=HEIGHT
        H=rotate(H,0. if lower else phase,'z')
        Z=np.where((s<=1)[...,None],H,rim[j])
        if lower: Z[...,2]*=-1
        result.append(Z)
    return result


def jets(s,u,B=None,lower=False,phase=0.,keys=KEYS,cartesian=False):
    s=np.atleast_1d(s);u=np.atleast_1d(u)
    out=paired(s[:,None],u[None,:],B,lower,phase)
    return [out[KEYS.index(key)] if cartesian else rotate(out[KEYS.index(key)],-u[None,:],'z') for key in keys]


def target(s,B=UPPER):
    s=np.asarray(s)
    r=np.minimum(s,1.)
    _,bp,_=profile(r,B)
    a=np.clip((s-1)/L,0.,1.)
    g=np.where(s<=1,r*r,(1+arc(a,np.cos))**2)
    return np.stack([1+(r*bp)**2/2,0.*s,g],axis=-1)


class Mark:
    def __init__(self,path):
        self.path=Path(path)
        d=json.loads(self.path.read_text())
        self.B=float(d.get('amplitude',UPPER))
        self.target_B=float(d.get('targetAmplitude',self.B))
        self.n=d['degree']
        self.c=np.asarray(d['coefficients'])
        self.sha=hashlib.sha256(self.path.read_bytes()).hexdigest()

    def evaluate(self,s,u,phase=0.,cartesian=False,keys=KEYS):
        s=np.atleast_1d(s)[:,None]
        u=np.atleast_1d(u)[None,:]
        v=u-phase
        x=np.minimum(s,1.)**2
        def radial(c):
            n=len(c)-1
            b=np.zeros(n+5)
            for j,vv in enumerate(c):
                b[j+1]=vv*comb(n,j)/comb(n+4,j+1)
            def eval_one(k):
                ctrl=b.copy()
                for i in range(k):
                    ctrl=(len(ctrl)-1)*np.diff(ctrl)
                deg=len(ctrl)-1
                return sum(vv*comb(deg,i)*x**i*(1-x)**(deg-i) for i,vv in enumerate(ctrl))
            return [eval_one(i) for i in range(3)]
        A,Ad,Add=radial(self.c[:self.n+1])
        H,Hd,Hdd=radial(self.c[self.n+1:])
        C,S=np.cos(2*v),np.sin(2*v)
        # Coordinates here use original u; physical phase rotates after mark.
        R=s*(1+A*C)
        U=u+H*S
        Rs=1+(A+2*x*Ad)*C
        Ru=-2*s*A*S
        Rss=(6*s*Ad+4*s*x*Add)*C
        Rsu=-2*(A+2*x*Ad)*S
        Ruu=-4*s*A*C
        Us=2*s*Hd*S
        Uu=1+2*H*C
        Uss=(2*Hd+4*x*Hdd)*S
        Usu=4*s*Hd*C
        Uuu=-4*H*S
        P,V,W,J,K,D=paired(R,U,self.B,False,phase)
        i,j,k,l,a,b,c,d,e,f=[np.asarray(val)[...,None] for val in (Rs,Us,Ru,Uu,Rss,Rsu,Ruu,Uss,Usu,Uuu)]
        T={(0,0):P,(1,0):i*V+j*W,(0,1):k*V+l*W,
           (2,0):i*i*J+2*i*j*K+j*j*D+a*V+d*W,
           (1,1):i*k*J+(i*l+k*j)*K+j*l*D+b*V+e*W,
           (0,2):k*k*J+2*k*l*K+l*l*D+c*V+f*W}
        return [T[z] if cartesian else rotate(T[z],-u,'z') for z in keys]


if __name__=='__main__':
    import sys
    U=Mark(sys.argv[1]).evaluate if len(sys.argv)>1 else jets
    evaluate=lambda s,u:U(s,u,phase=.43,cartesian=True)
    angle=np.linspace(.13,2.88,17);rad=.51;h=1e-5
    P,V,U0,A,B,D=evaluate(rad,angle)
    DX=[(a-b)/(2*h) for a,b in zip(evaluate(rad+h,angle),evaluate(rad-h,angle))]
    DU=[(a-b)/(2*h) for a,b in zip(evaluate(rad,angle+h),evaluate(rad,angle-h))]
    err=max(np.max(abs(a-b)) for a,b in [(DX[0],V),(DU[0],U0),(DX[1],A),(DX[2],B),(DU[1],B),(DU[2],D)])
    assert err<1e-7
    print(json.dumps(dict(true_cartesian_difference=float(err),pole_height=HEIGHT,waist=WAIST,
                          analytical_whole_unmarked=str(Fraction(32,657)),source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())))
