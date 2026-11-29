"""Continuous Cartesian correction words on the two nonrigid lips of one closed torus."""
import numpy as np
from numpy.polynomial.chebyshev import chebval,chebder
import ruled_closed_core as core
import ruled_closed_lip_geometry as gg


FAMILIES=("material-harmonics","moving-longitude","coupled-shear")


def layout(sp):
    return (2,sp["radial_modes"],2*sp["angular_modes"]+1,sp["time_modes"],3)


def lift(z,ns):
    u=np.zeros(layout(ns));u[:,:z.shape[1],:z.shape[2],:z.shape[3],:]=z
    return u


def radial(t,n):
    t=np.asarray(t);a=2*t-1
    h=256*t**4*(1-t)**4
    hp=1024*t**3*(1-t)**3*(1-2*t)
    hpp=3072*t**2*(1-t)**2*(1-2*t)**2-2048*t**3*(1-t)**3
    out=np.empty((3,len(t),n))
    for i in range(n):
        c=np.eye(n)[i];v=chebval(a,c);p=2*chebval(a,chebder(c));P=4*chebval(a,chebder(c,2))
        out[0,:,i]=h*v;out[1,:,i]=hp*v+h*p;out[2,:,i]=hpp*v+2*hp*p+h*P
    return out


def angular(psi,alpha,n,family,dr):
    if family=="material-harmonics":ang=psi;ap=np.ones_like(psi);app=0*psi
    elif family=="moving-longitude":
        tau,ap,app,*_=dr.values(psi,alpha);ang=tau-1.20*alpha
    else:
        # Global shear plus a traveling phase; physical material psi stays fixed.
        v=psi-.9*np.pi*alpha;ang=psi+.27*np.sin(v)-.40*alpha
        ap=1+.27*np.cos(v);app=-.27*np.sin(v)
    z=np.empty((3,len(psi),2*n+1));z[0,:,0]=1.;z[1:,:,0]=0.
    k=np.arange(1,n+1)[None,:];c=np.cos(ang[:,None]*k);s=np.sin(ang[:,None]*k)
    h=k*ap[:,None];hh=k*app[:,None]
    z[0,:,1::2]=c;z[0,:,2::2]=s;z[1,:,1::2]=-s*h;z[1,:,2::2]=c*h
    z[2,:,1::2]=-c*h*h-s*hh;z[2,:,2::2]=-s*h*h+c*hh
    return z


def temporal(alpha,n):
    x=np.arange(n);z=(np.cos(np.pi*alpha*x)-1)*.5;z[0]=1.
    return z


PAIRS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class Tile:
    def __init__(self,world,piece,x,psi,alpha):
        self.piece=piece;self.alpha=alpha;self.shape=(len(x),len(psi))
        t,q=np.meshgrid(x,psi,indexing="ij");self.base=gg.chart(world.guide,piece,t,q,alpha)
        self.rb=radial(x,world.sp["radial_modes"])
        self.ab=angular(psi,alpha,world.sp["angular_modes"],world.family,world.donor)
        self.tw=temporal(alpha,world.sp["time_modes"])

    def forward(self,z):
        a=np.einsum("ijtd,t->ijd",z,self.tw,optimize=True)
        return np.stack([np.einsum("xi,ijd,qj->xqd",self.rb[r],a,self.ab[j],optimize=True)
                         for r,j in PAIRS],axis=2)

    def transpose(self,forces):
        v=sum(np.einsum("xi,xqd,qj->ijd",self.rb[r],forces[:,:,i],self.ab[j],optimize=True)
               for i,(r,j) in enumerate(PAIRS))
        return v[:,:,None,:]*self.tw[None,None,:,None]


class World:
    def __init__(self,sp,family,design,z,radial_eval=None):
        self.sp=sp;self.z=z;self.family=family
        self.donor=core.Director(radial_eval or sp["director_divisions"])
        self.guide=gg.Guide(self.donor,design["radius"],design["height"],design["edge"],translated=(family=="coupled-shear"))
        self.design=design
    def chart(self,piece,x,psi,alpha):
        x,psi=np.broadcast_arrays(np.asarray(x),np.asarray(psi));sh=x.shape
        flat=x.ravel();q=psi.ravel();base=gg.chart(self.guide,piece,x,psi,alpha).reshape(-1,6,3)
        if piece in (1,3):
            a=self.z[(piece-1)//2];at=np.einsum("ijtd,t->ijd",a,temporal(alpha,self.sp["time_modes"]),optimize=True)
            # Unique ordinates keep regular mesh terminal queries inexpensive.
            ux,ii=np.unique(flat,return_inverse=True);uq,jj=np.unique(q,return_inverse=True)
            r=radial(ux,self.sp["radial_modes"]);b=angular(uq,alpha,self.sp["angular_modes"],self.family,self.donor)
            for k,(rx,aq) in enumerate(PAIRS):
                if len(ux)*len(uq)<3*len(q):
                    field=np.einsum("xi,ijd,qj->xqd",r[rx],at,b[aq],optimize=True)
                    base[:,k]+=field[ii,jj]
                else:
                    base[:,k]+=np.einsum("ni,ijd,nj->nd",r[rx,ii],at,b[aq,jj],optimize=True)
        return base.reshape(sh+(6,3))
    def read(self,x,psi,alpha):
        x,psi=np.broadcast_arrays(np.asarray(x),np.asarray(psi));sh=x.shape;x=np.mod(x.ravel(),4.)
        q=psi.ravel();o=np.empty((len(x),6,3))
        for j in range(4):
            keep=np.floor(x).astype(int)==j
            if np.any(keep):o[keep]=self.chart(j,x[keep]-j,q[keep],alpha)
        return o.reshape(sh+(6,3))
