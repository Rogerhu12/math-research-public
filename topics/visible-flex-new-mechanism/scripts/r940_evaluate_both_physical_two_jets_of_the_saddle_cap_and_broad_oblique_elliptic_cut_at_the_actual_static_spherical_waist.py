"""Two spatial derivatives of the fixed lower shell and its moving Enneper counterpart."""
import numpy as np


DIRECTION = np.array([.6, 0., -.8])
DELTA = .025
OFFSET = .50
ZETA = 3.2481


def smooth_positive(t):
    u=np.clip((t+DELTA)/(2*DELTA),0.,1.)
    h=np.where(t>=DELTA,t,2*DELTA*(7*u**5-14*u**6+10*u**7-2.5*u**8))
    d=u**4*(35-84*u+70*u**2-20*u**3)
    dd=140*u**3*(1-u)**3/(2*DELTA)
    ddd=420*u**2*(1-u)**2*(1-2*u)/(2*DELTA)**2
    return h,d,dd,ddd


def coefficients(v):
    """Actual scalar radius and normal correction as functions of v dot n*."""
    a=v@DIRECTION
    lo=np.full_like(a,.58,dtype=float)
    hi=np.full_like(a,.80,dtype=float)
    for _ in range(55):
        t=(hi+lo)/2
        f=t*t-.64+smooth_positive(6*t*a-ZETA)[0]
        lo=np.where(f<0,t,lo);hi=np.where(f<0,hi,t)
    t=(lo+hi)/2
    _,d,dd,ddd=smooth_positive(6*t*a-ZETA)
    ft=2*t+6*a*d
    dt=-6*t*d/ft
    ddt=-((2+36*a*a*dd)*dt**2+2*(6*d+36*t*a*dd)*dt+36*t*t*dd)/ft
    q1=6*(dt*a+t)
    q2=6*(ddt*a+2*dt)
    return t,dt,ddt,3*d,3*dd*q1,3*(ddd*q1*q1+dd*q2)


def lower_world_jet(v,v1,v2,v11,v12,v22):
    """Unit-ray 2-jet input; returns (X,X1,X2,X11,X12,X22), outward normal."""
    t,dt,ddt,e,de,dde=coefficients(v)
    def scale(x,y):
        return np.expand_dims(x,-1)*y
    vdir=[v1,v2]
    a1,a2=(vi@DIRECTION for vi in vdir)
    ai=[a1,a2]
    core=scale(t,v)
    ell=core+scale(e,DIRECTION)
    length=np.linalg.norm(ell,axis=-1)
    n=scale(1/length,ell)
    yi=[]; ni=[]; li=[]; si=[]
    for i in range(2):
        dv=scale(dt*ai[i],v)+scale(t,vdir[i])
        dl=dv+scale(de*ai[i],DIRECTION)
        ds=np.einsum('...i,...i->...',dl,n)
        yi.append(dv);li.append(dl);si.append(ds)
        ni.append(scale(1/length,dl-scale(ds,n)))
    points=[core+OFFSET*n,yi[0]+OFFSET*ni[0],yi[1]+OFFSET*ni[1]]
    for (i,j),vij in zip(((0,0),(0,1),(1,1)),(v11,v12,v22)):
        aij=vij@DIRECTION
        dy=(scale(ddt*ai[i]*ai[j]+dt*aij,v)+scale(dt*ai[i],vdir[j])
            +scale(dt*ai[j],vdir[i])+scale(t,vij))
        dl=dy+scale(dde*ai[i]*ai[j]+de*aij,DIRECTION)
        ds=np.einsum('...i,...i->...',n,dl)+np.einsum('...i,...i->...',ni[i],li[j])
        dnormal=scale(1/length,dl-scale(ds,n)-scale(si[i],ni[j])-scale(si[j],ni[i]))
        points.append(dy+OFFSET*dnormal)
    return tuple(points),n


def lower_angles(polar,argument):
    """Polar angle from +z; use pi/2 through pi for the lower body."""
    p,u=np.broadcast_arrays(polar,argument)
    c,s=np.cos(p),np.sin(p)
    er=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)
    ep=np.stack((-np.sin(u),np.cos(u),np.zeros_like(u)),axis=-1)
    ez=np.array([0.,0.,1.])
    v=s[...,None]*er+c[...,None]*ez
    vp=c[...,None]*er-s[...,None]*ez
    vu=s[...,None]*ep
    return lower_world_jet(v,vp,vu,-v,c[...,None]*ep,-s[...,None]*er)


def upper(radius,argument,phase=0.,height=1.71):
    """Jets in the original true material radius and argument."""
    r,u,t=np.broadcast_arrays(radius,argument,phase)
    e=np.exp(1j*u);h=np.exp(-1j*(3*u+4*t))
    c=np.cos(2*(u+t));s=np.sin(2*(u+t))
    def xyz(horizontal,z):
        return np.stack((horizontal.real,horizontal.imag,z),axis=-1)
    out=(xyz(r*e-r**3*h/3,height+r**2*c),xyz(e-r**2*h,2*r*c),
         xyz(1j*(r*e+r**3*h),-2*r**2*s),xyz(-2*r*h,2*c),
         xyz(1j*(e+3*r**2*h),-4*r*s),xyz(-r*e+3*r**3*h,-4*r**2*c))
    n=xyz(-2*r*np.exp(-1j*(u+2*t)),1-r**2)/(1+r**2)[...,None]
    return out,n
