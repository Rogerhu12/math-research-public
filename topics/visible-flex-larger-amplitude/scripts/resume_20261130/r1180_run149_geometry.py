"""Same Cartesian level and its true physical Hessian, R1180 at eta=0.

Input family names parameterize the upper half (the lower half is obtained by
the exact (X,Y,z)->(X,-Y,-z) central half-turn of both surfaces). Rounded
sectors use n_y signed, n_x >=0; reflection supplies n_x <=0. The two flat
normal directions each have an independent whole material facet coordinate.
"""
import numpy as np
from r1180_run149_interval import I, interval as c, where, tri
from r1180_run149_primitives import section, clock, easing_inverse


ROUNDED=('round-negative','round-positive')
KINDS=ROUNDED+('flat-X','flat-Y-negative','flat-Y-positive')
RADII=(.93,.917,.877)


def forms(kind,tau,Z,a,tab):
    level,hp,hpp,f,fp,fpp=section(Z)
    theta=c('.34')*tau
    w,wd=clock(Z)
    phi=theta*w; k=theta*wd
    sn,cs=tri(phi),tri(phi,True)
    iy,iz,wy,wz=tab.values(Z,theta,f)
    de=(wy*cs-wz*sn)/f
    du=(wy*sn+wz*cs)/f
    # Proved global enclosures in R1180 Section 3 (slightly widened).
    de=de.bound(.907,1.04); du=du.bound(-.195,.369)
    ie=where(Z.hi<=280.,0.,iy*cs-iz*sn)
    iu=where(Z.hi<=280.,Z/100,iy*sn+iz*cs)
    if kind in ROUNDED:
        ny=a if kind=='round-positive' else -a
        nx=(1-ny.sq()).root()
        # From 2P-e^2 <= P'^2 <= 2P on each coordinate. Saturated cells
        # give the exact narrower formula when both coordinates exceed easing.
        q=I((2*level-c('.0002')).root().lo,(2*level).root().hi)
        both=(q.lo*nx.lo>.00501)&(q.lo*a.lo>.00501)
        q=where(both,(2*level-c('.0001')/14).root(),q)
        gx=q*nx; jy=q*ny
        g2,dx=easing_inverse(gx); j2,dy=easing_inverse(jy)
        x=c('1.04')+dx
        y=c('.08')+dy if kind=='round-positive' else -(c('.08')+dy)
    elif kind=='flat-X':
        # J=0, Y ranges over the entire flat face, G' is positive.
        q=(2*level-c('.0001')/28).root()
        nx,ny=I(1.),I(0.);gx,jy=q,I(0.)
        x=c('1.045')+q;y=c('.08')*a;g2,j2=I(1.),I(0.)
    else:
        # G=0, X moves across the full original flat side.
        sign=1 if kind=='flat-Y-positive' else -1
        q=(2*level-c('.0001')/28).root()
        nx,ny=I(0.),I(float(sign));gx,jy=I(0.),sign*q
        x=c('1.04')*a;y=sign*(c('.085')+q);g2,j2=I(0.),I(1.)
    s=(y/f).bound(-1.,1.)
    b=s*fp
    det=(de-b*du).bound(.50,2.)
    ne=((1-b*du)*jy-du*hp)/det
    nu=(de*hp-b*(1-de)*jy)/det
    norm=(gx.sq()+ne.sq()+nu.sq()).root()
    ndiff=ne-jy
    npy=fp/f*ndiff
    nzz=k*ne+s*(fpp-2*fp.sq()/f)*ndiff-s*fp*k*nu
    # Two actual independent tangent vectors in inverse coordinates,
    # angular tangent (-n_y,n_x,0), radial (-h'/q)n + e_z.
    rx=-hp*nx/q; ry=-hp*ny/q
    p0x=-ny; p0e=de*nx; p0u=du*nx
    p1x=rx; p1e=de*ry+b*(1-de);p1u=du*ry+1-b*du
    g00=p0x.sq()+p0e.sq()+p0u.sq()
    g01=p0x*p1x+p0e*p1e+p0u*p1u
    g11=p1x.sq()+p1e.sq()+p1u.sq()
    b00=g2*ny.sq()+j2*nx.sq()
    b01=-g2*ny*rx+j2*nx*ry-npy*nx
    b11=g2*rx.sq()+j2*ry.sq()+hpp-2*npy*ry-nzz
    support=gx*x+jy*y+ne*ie+nu*iu
    return norm,support,(g00,g01,g11),(b00,b01,b11)


def grades(kind,tau,Z,a,tab,radii=RADII):
    norm,po,g,b=forms(kind,tau,Z,a,tab)
    ng=[norm*x for x in g]
    out=[]
    for r in radii:
        gap=po-c(r)*norm
        good=gap.lo>0
        star_failed=gap.hi<0
        curvature_failed=np.zeros_like(good)
        local_good=np.ones_like(good)
        lm=I(np.full_like(gap.lo,np.inf))
        for sign in (-1,1):
            m00,m01,m11=[u+sign*c(r)*v for u,v in zip(ng,b)]
            det=m00*m11-m01.sq()
            local_good=local_good & (m00.lo>0) & (det.lo>0)
            curvature_failed=curvature_failed | (det.hi<0) | (m00.hi<0) | (m11.hi<0)
            lm=I(np.minimum(lm.lo,np.minimum(m00.lo,det.lo)),
                 np.minimum(lm.hi,np.minimum(m11.hi,np.minimum(m00.hi,det.hi))))
        out.append((good&local_good,curvature_failed,star_failed,
                    gap.lo,gap.hi,lm.lo,lm.hi,local_good,good))
    return out
