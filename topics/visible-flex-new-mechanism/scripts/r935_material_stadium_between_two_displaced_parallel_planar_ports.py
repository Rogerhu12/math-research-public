"""A rounded convex slab with diagonally opposite circular material disks, a real saddle, and a nonrotational induced metric."""
import numpy as np
from scipy.interpolate import BSpline
from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import Jet,jet,sn,cs,length,smooth,smooth_d,smooth_dd

DELTA=1/250
RIM=1+DELTA
MINOR=.9
HALF=.002
PARALLEL=64/125
HEIGHT=HALF+PARALLEL
SPAN=2*HEIGHT
D_UPPER=5.06
MATERIAL=(np.sqrt(16+SPAN**2)-SPAN)/2
MARKS=[(-1-.18,-.13,.09,1e-9,.25),(-1+.18,-.13,.09,1e-9,.375),
       (-1-.18,.13,.09,1e-9,.5),(-1+.18,.13,.09,2e-9,.675)]


def inverse(a):return a.chain(1/a.v,-1/a.v**2,2/a.v**3)
def s5(a):return a.chain(smooth(a.v),smooth_d(a.v),smooth_dd(a.v))
def sext(X):return np.stack([np.stack(z.six(),axis=1) for z in X],axis=2)


def face(t,p,center):
    cp,sp=cs(p),sn(p)
    h=length(cp*cp+MINOR**2*sp*sp)
    ex,ey=cp*inverse(h),MINOR**2*sp*inverse(h)
    r=DELTA*t+(1-DELTA)*s5(t);w=s5(t-1)
    # The linear continuation r=1+DELTA(t-1) on the planar shoulder
    # follows from saturation of S5. Near the pole r is a smooth C2 radial chart.
    x=center+r*cp+w*(ex-center);y=r*sp+w*ey
    z=jet(np.full_like(t.v,HEIGHT*center))
    if center==1:
        rad=((x+.35)*(x+.35)+y*y)*(1/.24**2)
        hval=np.maximum(1-rad.v,0.)
        z=z+.003*rad.chain(hval**4,-4*hval**3,12*hval**2)
    return sext((x,y,z))


def side(t,p):
    cp,sp=cs(p),sn(p);eh=inverse(length(cp*cp+MINOR**2*sp*sp))
    ex,ey=cp*eh,MINOR**2*sp*eh
    t2=t*t;t3=t2*t;t4=t2*t2
    a=DELTA*(t-2*t3+t4);v=DELTA*(1-6*t2+4*t3)
    w=1-t
    S7=t4*(35+t*(-84+t*(70-20*t)))
    z=HALF*(1-2*S7);negz=280*HALF*t3*w*w*w
    speed=inverse(length(v*v+negz*negz))
    r=RIM+a+PARALLEL*negz*speed
    return sext((r*cp+ex,r*sp+ey,z+PARALLEL*v*speed))


def baseline(u,p):
    u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel();X=np.zeros((len(u),6,3))
    for upper in (True,False):
        ii=np.flatnonzero(u<=2 if upper else u>=3)
        if len(ii):
            t=Jet(u[ii] if upper else 5-u[ii],u=1. if upper else -1.)
            X[ii]=face(t,Jet(p[ii],p=1.),1 if upper else -1)
    ii=np.flatnonzero((u>2)&(u<3))
    if len(ii):X[ii]=side(Jet(u[ii]-2,u=1.),Jet(p[ii],p=1.))
    return X


def rotation(X,beta):
    c,s=np.cos(beta),np.sin(beta);Z=X.copy()
    Z[:,:,0]=c*X[:,:,0]-s*X[:,:,1];Z[:,:,1]=s*X[:,:,0]+c*X[:,:,1]
    return Z


def marks(Y,u):
    ret=Y.copy();ii=np.flatnonzero(u>=4)
    if not len(ii):return ret
    x=Jet(*Y[ii,:,0].T);y=Jet(*Y[ii,:,1].T);z=jet(np.zeros(len(ii)))
    for px,py,r,h,e in MARKS:
        t=((x-px)*(x-px)+(y-py)*(y-py))*(1/r**2)
        a=np.clip(t.v,0.,1.);g=1-a;d=1+e/2
        base=g**5*(1+a**d);s=-5*g**4*(1+a**d)+g**5*d*a**(d-1)
        ss=20*g**3*(1+a**d)-10*g**4*d*a**(d-1)+g**5*d*(d-1)*np.where(a>0,a,1.)**(d-2)
        z=z+h*t.chain(base,s,ss)
    ret[ii,:,2]-=np.stack(z.six(),axis=1)
    return ret


class MovingSlab:
    def __init__(self,cfg):
        self.cfg=cfg;self.cache={};n=cfg['radial'];self.m=cfg['angular']
        self.rank=n*(1+2*self.m)
        nk=n+6;kn=np.r_[[1.]*4,np.linspace(1.,4.,nk-2)[1:-1],[4.]*4]
        self.B=BSpline(kn,np.eye(nk)[:,3:-3],3,extrapolate=False)
        self.temporal=cfg['temporal']
        self.dim=1+3*self.rank*len(self.temporal)

    def raw(self,u,p,beta):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        key=(u.tobytes(),p.tobytes(),float(beta))
        if key in self.cache:return self.cache[key]
        X=baseline(u,p+beta);original=baseline(u,p)
        # Two boundary-compatible real motions on the same nonrotational material.
        centre=1-2*s5(Jet((u-1)/3,u=1/3))
        C=np.zeros_like(X);C[:,:,0]=np.stack(centre.six(),axis=1)
        alternate=rotation(original-C,beta)+C
        direction=alternate-X
        hard=(u<=1)|(u>=4)
        direction[hard]=0.
        # All validation is performed after applying the same exterior rigid motion.
        X[:,0,0]+=1
        Y=rotation(X,-beta);Y[:,0,0]-=1
        Y[hard]=original[hard]
        top=u<=1
        Y[top,0,0]+=2*(np.cos(beta)-1)
        Y[top,0,1]-=2*np.sin(beta)
        Y=marks(Y,u);direction=rotation(direction,-beta)
        # To simplify finite XYZ derivatives the free Cartesian columns are expressed
        # in the final physical frame. Their coefficients remain shared across phases.
        b=np.zeros((3,len(u),self.cfg['radial']));active=~hard
        if active.any():
            for j in range(3):b[j,active]=self.B(u[active],nu=j)
        A=[(np.ones(len(p)),np.zeros(len(p)),np.zeros(len(p)))]
        for k in range(1,self.m+1):
            ang=k*p;c=np.cos(ang);s=np.sin(ang)
            A.extend(((c,-k*s,-k*k*c),(s,k*c,-k*k*s)))
        A=np.array(A).transpose(1,2,0)
        F=np.stack([(b[i,:,:,None]*A[j,:,None,:]).reshape(len(u),self.rank) for i,j in
                    ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
        t=np.array([np.sin(j*beta) if j>0 else 1-np.cos(-j*beta) for j in self.temporal])
        if len(self.cache)>=14:self.cache.clear()
        self.cache[key]=Y,direction,F,t
        return self.cache[key]

    def six(self,u,p,beta,q,der=False):
        Y,D,F,t=self.raw(u,p,beta)
        if beta==0.:
            return (Y,np.zeros((*Y.shape,self.dim))) if der else Y
        Z=Y+D*q[0]+F@np.tensordot(t,q[1:].reshape(len(t),self.rank,3),axes=1)
        if not der:return Z
        J=np.zeros((*Z.shape,self.dim));J[:,:,:,0]=D
        for i,v in enumerate(t):
            for j in range(3):J[:,:,j,1+3*self.rank*i+j:1+3*self.rank*(i+1):3]=v*F
        return Z,J
