"""Initial-material Cartesian coordinates, true ambient shears and parallel bodies of sheared convex cores."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import (
    MovingSlab,Jet,jet,sn,cs,s5,inverse,length,sext,baseline,marks,rotation,HALF,HEIGHT,RIM,MINOR,DELTA,PARALLEL)

HILL_RADIUS=11/25
HILL_CURVATURE=5/3
TRANSITION=1/32


def sm_primitive(x,degree):
    """Integral or double integral of the clipped quintic step, continuous exact polynomial pieces."""
    t=np.clip(x,0.,1.)
    if degree==1:
        v=t**4*(2.5-3*t+t*t)
        return v+np.maximum(x-1,0.)
    v=t**5*(.5-.5*t+t*t/7)
    s=np.maximum(x-1,0.)
    return v+.5*s+.5*s*s


def height_profile(x,y,center,radius=HILL_RADIUS):
    """Physical radial cap and all its derivatives, preserving the exact flat extension."""
    dx=x-center[0];dy=y-center[1]
    rr=dx*dx+dy*dy;r=np.sqrt(np.maximum(rr.v,0.));s=np.minimum(r/radius,1.)
    delta=TRANSITION
    # g'(s) rises to 1, returns to 0 at 1/2, then continues by odd reflection.
    def low(q):
        h=(q-.5+delta)/delta
        # 1-S5((q-.5+d)/d) subtracts the second equal integral.
        I=delta*(sm_primitive(q/delta,1)-sm_primitive(h,1))
        J=delta**2*(sm_primitive(q/delta,2)-sm_primitive(h,2))
        a=np.clip(q/delta,0.,1.);b=np.clip(h,0.,1.)
        w=a**3*(10+a*(-15+6*a))-b**3*(10+b*(-15+6*b))
        return I,J,w
    t=np.minimum(s,1-s)
    shape,primitive,sign=low(t)
    half=low(np.array(.5))[1]
    value=HILL_CURVATURE*radius**2*np.where(s<.5,2*half-primitive,primitive)
    radial=-HILL_CURVATURE*radius*shape
    radial2=-HILL_CURVATURE*np.where(s<.5,sign,-sign)
    ok=(r>0)&(r<radius)
    rp=np.where(ok,r,1.)
    first=np.where(ok,radial/(2*rp),0.)
    second=np.where(ok,(radial2-radial/rp)/(4*rp**2),0.)
    return rr.chain(value,first,second)


def vec_jets(a):return [Jet(*a[:,:,i].T) for i in range(3)]


def original(u,p,terrain):
    a=baseline(u,p).copy()
    if terrain=='original':return a
    if terrain!='four wide negative rings':raise ValueError(terrain)
    for top,sign in [(u<=2,1),(u>=3,-1)]:
        idx=np.flatnonzero(top)
        if not len(idx):continue
        x,y,_=vec_jets(a[idx])
        f=sum((height_profile(x,y,(-sign*.53,cy)) for cy in (-.46,.46)),jet(np.zeros(len(idx))))
        a[idx,:,2]=np.stack((sign*(HEIGHT+f)).six(),axis=1)
    return a


def fixed_lower_relief(a,u,terrain):
    y=marks(a,u)
    idx=np.flatnonzero(u>=4.)
    if terrain=='four wide negative rings' and len(idx):
        x,yp,z=vec_jets(y[idx])
        small=height_profile(x,yp,(-.84,0.),radius=.18)
        y[idx,:,2]=np.stack((z-small).six(),axis=1)
    return y


def mother_z(u,a):
    z=a[:,:,2].copy()
    for top,sign in [(u<=2,1.),(u>=3,-1.)]:
        z[top]=0.;z[top,0]=sign*HEIGHT
    return z


def core_parallel(u,p,beta,X):
    """The side is exactly the true normal offset of the horizontally sheared inner closed convex core."""
    tr=np.array([2*(np.cos(beta)-1.),-2*np.sin(beta),0.])
    z=X.copy()
    top=u<=2;z[top,0]+=tr
    ids=np.flatnonzero((u>2)&(u<3))
    if len(ids):
        t=Jet(u[ids]-2,u=1.);ph=Jet(p[ids],p=1.)
        cp,sp=cs(ph),sn(ph);ie=inverse(length(cp*cp+MINOR**2*sp*sp))
        ex,ey=cp*ie,MINOR**2*sp*ie
        v=DELTA*(t-2*t*t*t+t*t*t*t)
        profile=t*t*t*t*(35+t*(-84+t*(70-20*t)))
        h=HALF*(1-2*profile)
        P=DELTA*(1-6*t*t+4*t*t*t);Q=280*HALF*t*t*t*(1-t)*(1-t)*(1-t)
        # Unnormalized L^{-T}N. The common normalizing factor of the initial normal cancels.
        nx=Q*cp;ny=Q*sp;nz=P-(tr[0]*nx+tr[1]*ny)*(1/(2*HALF))
        nr=inverse(length(nx*nx+ny*ny+nz*nz))
        tx=ex+(RIM+v)*cp+(1-profile)*tr[0]+PARALLEL*nx*nr
        ty=ey+(RIM+v)*sp+(1-profile)*tr[1]+PARALLEL*ny*nr
        z[ids]=sext((tx,ty,h+PARALLEL*nz*nr))
    return z


class PhysicalBasis:
    def __init__(self,cfg,parent=None):
        self.cfg=cfg;self.terrain=cfg['terrain'];self.parent=parent
        self.donor=MovingSlab(cfg) if parent is not None else None
        self.cache={};self.geom={};self.temporal=cfg['physical_time']
        self.centers=[]
        for layer,radius,count in cfg['physical_centers']:
            for height in cfg['physical_heights']:
                for j in range(count):
                    p=2*np.pi*(j+.23)/count
                    self.centers.append((layer*np.cos(p),layer*np.sin(p),height,radius))
        self.rank=10+len(self.centers);self.leading=2+(parent is not None)
        self.dim=self.leading+3*self.rank*len(self.temporal)
        self.scales=np.r_[np.full(self.leading,cfg['seed_trust']),
                          np.full(self.dim-self.leading,cfg['physical_trust'])]
    def fields(self,u,p):
        key=(u.tobytes(),p.tobytes())
        if key in self.cache:return self.cache[key]
        a=original(u,p,self.terrain);X=fixed_lower_relief(a,u,self.terrain)
        x,y,_=vec_jets(X);z=Jet(*mother_z(u,a).T)
        one=jet(np.ones(len(u)));s=(z+HEIGHT)*(1/(2*HEIGHT))
        rplus=(x-1)*(x-1)+y*y;rminus=(x+1)*(x+1)+y*y
        outplus=s5((rplus-1.)*(1/.56));outminus=s5((rminus-1.)*(1/.56))
        gate=(one-s*(one-outplus))*(one-(one-s)*(one-outminus))
        xx=x*.5;yy=y*.5;zz=z*(1/HEIGHT)
        raw=[one,xx,yy,zz,xx*yy,xx*zz,yy*zz,xx*xx,yy*yy,zz*zz]
        for cx,cy,cz,r in self.centers:
            A=x-cx;B=y-cy;C=z-cz
            d=(A*A+B*B+C*C)*(1/r**2)
            h=np.maximum(1-d.v,0.)
            raw.append(d.chain(h**4,-4*h**3,12*h*h))
        bank=np.stack([np.stack((gate*t).six(),axis=1) for t in raw],axis=2)
        # The ideal gate has zero full two-jet on both hard disks, including their circular boundary.
        bank[(u<=1)|(u>=4)]=0.
        if len(self.cache)>=16:self.cache.clear()
        self.cache[key]=(X,a,s,bank)
        return self.cache[key]
    def six(self,u,p,beta,q,der=False):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        X,a,s,bank=self.fields(u,p)
        if beta==0.:return (X.copy(),np.zeros((*X.shape,self.dim))) if der else X.copy()
        key=(u.tobytes(),p.tobytes(),float(beta))
        if key in self.geom:Y,columns=self.geom[key]
        else:
            tr=np.array([2*(np.cos(beta)-1.),-2*np.sin(beta),0.])
            Y=X+np.stack(s.six(),axis=1)[:,:,None]*tr
            rot=original(u,p+beta,self.terrain);rot[:,0,0]+=1.
            rot=rotation(rot,-beta);rot[:,0,0]-=1.;rot=fixed_lower_relief(rot,u,self.terrain)
            zz=core_parallel(u,p,beta,X)
            cols=[rot-Y,zz-Y]
            if self.donor is not None:cols.append(self.donor.six(u,p,beta,self.parent)-Y)
            columns=np.stack(cols,axis=3);columns[(u<=1)|(u>=4)]=0.
            if len(self.geom)>=110:self.geom.clear()
            self.geom[key]=(Y,columns)
        ts=np.array([np.sin(k*beta) if k>0 else 1-np.cos(k*beta) for k in self.temporal])
        L=self.leading
        v=Y+columns@q[:L]+bank@np.tensordot(ts,q[L:].reshape(len(ts),self.rank,3),axes=1)
        if not der:return v
        J=np.zeros((*v.shape,self.dim));J[:,:,:,:L]=columns
        for j,t in enumerate(ts):
            for k in range(3):J[:,:,k,L+j*3*self.rank+k:L+(j+1)*3*self.rank:3]=t*bank
        return v,J
