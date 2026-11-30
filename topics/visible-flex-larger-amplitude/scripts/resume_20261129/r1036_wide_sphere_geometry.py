"""Finite C2 Bishop frame and elementary meridian geometry of the wide R1036 shell."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from functools import lru_cache

A, B, WIDTH = 1.65, 4.65, 3.0
AMP = .595
TAU = 2*np.pi
AX, AY, CENTER = 7.125, 6.8, 1.375
NFRAME = 769
ORDER = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
MARKS = ((-1.,-.6,.21,0.),(.60,-.65,.37,0.),(.10,.75,.55,0.),(.75,.39,.73,-1.))


def cross_matrix(v):
    v=np.asarray(v)
    m=np.zeros(v.shape[:-1]+(3,3))
    m[...,0,1]=-v[...,2]; m[...,0,2]=v[...,1]
    m[...,1,0]=v[...,2]; m[...,1,2]=-v[...,0]
    m[...,2,0]=-v[...,1]; m[...,2,1]=v[...,0]
    return m


def omega(r):
    r=np.asarray(r,dtype=float)
    x=np.pi*(r-A)/WIDTH; s=np.sin(x); c=np.cos(x)
    u=AMP*np.stack((s*s,np.sqrt(6.)*s*s*c,0*s),-1)
    ur=(AMP*np.pi/WIDTH)*np.stack((2*s*c,np.sqrt(6.)*s*(2*c*c-s*s),0*s),-1)
    mask=(r>A)&(r<B)
    u=np.where(mask[...,None],u,0.);ur=np.where(mask[...,None],ur,0.)
    w=u/r[...,None]
    return w,(ur-w)/r[...,None]


def prod(q,v):
    return np.concatenate(((q[...,0]*v[...,0]-np.sum(q[...,1:]*v[...,1:],-1))[...,None],
        q[...,:1]*v[...,1:]+v[...,:1]*q[...,1:]+np.cross(q[...,1:],v[...,1:])),axis=-1)


def pure(v):
    return np.concatenate((np.zeros(v.shape[:-1]+(1,)),v),axis=-1)


def zrot(x):
    c=np.cos(x);s=np.sin(x);z=np.zeros_like(c);o=np.ones_like(c)
    return np.stack((np.stack((c,-s,z),-1),np.stack((s,c,z),-1),np.stack((z,z,o),-1)),-2)


def qmat(q,qr,qrr):
    v=q[...,1:];vr=qr[...,1:];vrr=qrr[...,1:]
    a=q[...,0,None,None];ar=qr[...,0,None,None];arr=qrr[...,0,None,None]
    k=cross_matrix(v);kr=cross_matrix(vr);krr=cross_matrix(vrr)
    eye=np.eye(3)
    return (eye+2*(a*k+k@k),2*(ar*k+a*kr+kr@k+k@kr),
            2*(arr*k+2*ar*kr+a*krr+krr@k+2*kr@kr+k@krr))


class Bishop:
    """One fixed Hermite polynomial field, normalized as a quaternion before differentiating."""
    def __init__(self):
        knots=np.linspace(A,B,NFRAME)
        def fun(r,q):
            w,_=omega(r)
            return .5*prod(q,pure(w))
        res=solve_ivp(fun,(B,A),[1.,0.,0.,0.],method="DOP853",t_eval=knots[::-1],
                      rtol=2.5e-14,atol=6e-16,max_step=.018)
        if not res.success or len(res.t)!=len(knots):
            raise RuntimeError("complete Bishop frame integration failed: "+res.message)
        q=res.y[:,::-1].T.copy()
        q/=np.linalg.norm(q,axis=1,keepdims=True)
        w,wr=omega(knots);qa=.5*prod(q,pure(w))
        qb=.5*(prod(qa,pure(w))+prod(q,pure(wr)))
        self.q=BPoly.from_derivatives(knots,[[x,y,z] for x,y,z in zip(q,qa,qb)])
        self.S=self.values(np.array(A))[0]
        n=self.S[:,2]
        theta=float(np.arccos(np.clip(n[2],-1,1)))
        # Orient the true tilted normal so the registered half turn raises the actual +x roof tip.
        # S ey convention is irrelevant; for n=(nx,ny,nz), zcomponent of held R at pi on e_x is -2*nz*nx.
        yaw=np.pi-np.arctan2(n[1],n[0])
        self.yaw=zrot(yaw);self.theta=theta
        self.S=self.yaw@self.S@self.yaw.T

    def values(self,r):
        x=np.asarray(r,float);cl=np.clip(x,A,B)
        w=self.q(cl);v=self.q(cl,1);b=self.q(cl,2)
        l=np.linalg.norm(w,axis=-1,keepdims=True)
        q=w/l;lp=np.sum(q*v,axis=-1,keepdims=True)
        qp=(v-lp*q)/l
        lpp=np.sum(qp*v+q*b,axis=-1,keepdims=True)
        qpp=(b-lpp*q-2*lp*qp)/l
        on=(x>=A)&(x<=B)
        res=qmat(q,np.where(on[...,None],qp,0.),np.where(on[...,None],qpp,0.))
        if hasattr(self,"yaw"):
            return tuple(self.yaw@a@self.yaw.T for a in res)
        return res


@lru_cache(maxsize=1)
def bishop():
    return Bishop()


def apply(m,p):
    return np.einsum("...ij,...j->...i",m,p,optimize=True)


def ring_jets(r,q):
    r,q=np.broadcast_arrays(np.asarray(r,float),np.asarray(q,float))
    unique,inv=np.unique(r,return_inverse=True)
    S,Sp,Spp=(j[inv].reshape(r.shape+(3,3)) for j in bishop().values(unique))
    zero=np.zeros_like(q)
    e=np.stack((np.cos(q),np.sin(q),zero),-1);t=np.stack((-np.sin(q),np.cos(q),zero),-1)
    z=r[...,None];se=apply(S,e);st=apply(S,t);pe=apply(Sp,e)
    return np.stack((z*se,se+z*pe,z*st,2*pe+z*apply(Spp,e),st+z*apply(Sp,t),-z*se),-2)


def roof_radius(q):
    q=np.asarray(q);c=np.cos(q);s=np.sin(q)
    g=c*c/AX**2+s*s/AY**2
    j=CENTER*c/AX**2
    R=(j+np.sqrt(j*j+g*(1-CENTER**2/AX**2)))/g
    gp=2*s*c*(1/AY**2-1/AX**2)
    gpp=2*(c*c-s*s)*(1/AY**2-1/AX**2)
    jp=-CENTER*s/AX**2;jpp=-j
    den=2*(g*R-j)
    Rp=(2*jp*R-gp*R**2)/den
    Rpp=-(gpp*R**2-2*jpp*R+2*(2*gp*R-2*jp)*Rp+2*g*Rp**2)/den
    return R,Rp,Rpp


def marker(x,y):
    """True R1036 lower marks and analytic Cartesian graph derivatives including their centers."""
    x,y=np.broadcast_arrays(x,y)
    ret=np.zeros(x.shape+(6,))
    for xx,yy,d,e in MARKS:
        u=x-xx;v=y-yy;s=(u*u+v*v)/.18**2;inside=s<1
        safe=np.maximum(s,1e-280)
        a=1+d/2
        h=np.maximum(1-s,0)
        g=e+s**a;gp=a*s**(a-1);gpp=a*(a-1)*safe**(a-2)
        f=h**5*g;fp=-5*h**4*g+h**5*gp;fpp=20*h**3*g-10*h**4*gp+h**5*gpp
        sx=2*u/.18**2;sy=2*v/.18**2;sxx=2/.18**2
        val=np.stack((f,fp*sx,fp*sy,fpp*sx*sx+fp*sxx,fpp*sx*sy,fpp*sy*sy+fp*sxx),-1)
        ret+=1e-11*np.where(inside[...,None],val,0.)
    return ret


def meridian(u):
    """Analytic convex base turn of length <=.025 and exact .55 outer normal offset."""
    u=np.asarray(u,float)
    width=.025
    middle=1.1-width
    total=2*width+middle
    l=u*total
    reflected=l>width+middle
    v=np.where(reflected,total-l,l)/width
    v=np.clip(v,0.,1.)
    j=v**3*(10+v*(-15+6*v))
    jp=30*v*v*(1-v)**2
    jpp=60*v*(1-v)*(1-2*v)
    prim=v**4*(2.5+v*(-3+v))
    base=width*(v-prim);height=-.55-width*prim
    speed=np.hypot(j,1-j)
    n=np.stack((j,1-j),-1)/speed[...,None]
    np0=np.stack((jp,-jp),-1);npp0=np.stack((jpp,-jpp),-1)
    sp=np.sum(n*np0,-1)
    dn=(np0-sp[...,None]*n)/speed[...,None]
    spp=np.sum(dn*np0+n*npp0,-1)
    ddn=(npp0-spp[...,None]*n-2*sp[...,None]*dn)/speed[...,None]
    g=np.stack((base,height),-1)+.55*n
    gp=np.stack((width*(1-j),-width*j),-1)+.55*dn
    gpp=np.stack((-width*jp,-width*jp),-1)+.55*ddn
    scale=np.where(reflected,-total/width,total/width)
    gp*=scale[...,None];gpp*=scale[...,None]**2
    g[...,1]=np.where(reflected,-2.20-g[...,1],g[...,1])
    gp[...,1]=np.where(reflected,-gp[...,1],gp[...,1])
    gpp[...,1]=np.where(reflected,-gpp[...,1],gpp[...,1])
    straight=(l>width)&(l<width+middle)
    g=np.where(straight[...,None],np.stack((np.full_like(l,.55+width/2),-.55-width/2-(l-width)),-1),g)
    gp=np.where(straight[...,None],np.stack((0*l,-total+0*l),-1),gp)
    gpp=np.where(straight[...,None],0.,gpp)
    return g,gp,gpp
