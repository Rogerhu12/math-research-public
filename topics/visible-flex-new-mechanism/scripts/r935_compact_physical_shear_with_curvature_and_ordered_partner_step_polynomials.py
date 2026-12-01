"""Compact transverse shear, honest six-jets and the small univariate polynomials of its moving curvature and partners."""
from fractions import Fraction
from functools import lru_cache

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss

from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,box

Q=Fraction
EYE=np.eye(2)
PAIR=((0,0),(0,1),(1,1))


def ratios(normal):
    n=np.asarray(normal,float)
    flip=1 if n[2]>=0 else -1
    v=n*np.array([1,flip,flip])
    return [int(np.rint((2**24)*v[i]/(1+v[2]))) for i in (0,1)]+[flip]


@lru_cache(None)
def frame(pair):
    x,y,flip=pair;u=Q(x,2**24);v=Q(y,2**24)
    d=1+u*u+v*v
    rows=[[1-u*u+v*v,-2*u*v,-2*u],[-2*u*v,1+u*u-v*v,-2*v],[2*u,2*v,1-u*u-v*v]]
    return tuple(tuple(a*s/d for a,s in zip(r,(1,flip,flip))) for r in rows)


def axes(s):
    return np.asarray(frame(tuple(s['pole'])),float)


def clock(s,leg,t):
    if leg!=s['leg'] or t==0:return 0.
    center,width=s['time'],s['time_radius']
    u=(t-center)/width
    mask=max(0.,1.-u*u)**3
    return (t/center)**2*mask*((1.-t)/(1.-center))**2 if s['fixed_end'] else (t/center)**2*mask


def potential(x,s):
    e=axes(s)[:2];v=(np.asarray(x)-np.asarray(s['center']))@e.T
    B=np.asarray(s['matrix']);r2=s['radius']**2
    u=v@B;quad=.5*np.sum(u*v,axis=-1)
    ds=-2*v/r2
    h=np.maximum(0.,1.-np.sum(v*v,axis=-1)/r2)
    grad=(h**4)[:,None]*u+(4*quad*h**3)[:,None]*ds
    sym=u[:,:,None]*ds[:,None,:]+ds[:,:,None]*u[:,None,:]
    D=h[:,None,None]**4*B+(4*h**3)[:,None,None]*sym
    D+=quad[:,None,None]*((12*h*h)[:,None,None]*(ds[:,:,None]*ds[:,None,:])-(8*h**3/r2)[:,None,None]*EYE)
    return quad*h**4,grad@e,e.T@D@e


def shape(Y,s,leg,t,unit=False):
    a=clock(s,leg,t)*(1. if unit else s['step'])
    if not a:return np.zeros_like(Y) if unit else Y
    f,g,B=potential(Y[:,0],s);T=Y[:,1:3]
    f2=np.einsum('nkd,nd->nk',Y[:,3:],g)
    h=T@B@T.swapaxes(1,2)
    delta=a*np.column_stack((f,np.einsum('nid,nd->ni',T,g),f2+h[:,(0,0,1),(0,1,1)]))[:,:,None]*axes(s)[2]
    return delta if unit else Y+delta


def frame_at(y):
    t=y[1:3];I=t@t.T;n=np.cross(*t);n/=np.linalg.norm(n)
    b=y[3:]@n;return t,I,n,b[[0,1,1,2]].reshape(2,2)


def at_curvature(y,tau,leg,t,spatial_width,temporal_width,fixed):
    T,I,N,B=frame_at(y);L=np.linalg.inv(np.linalg.cholesky(I));k,v=np.linalg.eigh(L@B@L.T)
    m=np.linalg.inv(L);delta=m@(v@np.diag(np.clip(k,-.85/tau,.85/tau)-k)@v.T)@m.T
    par=ratios(N);e=np.array(frame(tuple(par)),float);A=np.linalg.inv(T@e[:2].T)
    h=A@delta@A.T/(N@e[2])
    return dict(center=y[0].tolist(),pole=par,matrix=((h+h.T)/2).tolist(),radius=spatial_width,
                leg=leg,time=t,time_radius=temporal_width,fixed_end=bool(fixed),step=0.)


def move_patch(y,normal,leg,t,spatial_width,temporal_width,magnitude,fixed=False):
    # Center value changes through a displaced quadratic bump, with a genuine ambient derivative field everywhere.
    pole=ratios(normal);e=np.asarray(frame(tuple(pole)),float)
    radius=spatial_width;center=y[0]-.5*radius*e[0]
    h=2*magnitude/(.25*radius**2*(.75**4))
    return dict(center=center.tolist(),pole=pole,matrix=[[h,0.],[0.,0.]],radius=radius,
                leg=leg,time=t,time_radius=temporal_width,fixed_end=bool(fixed),step=0.)


def line(x,y):return Polynomial([float(x),float(y)])
def addv(a,b):return sum((x*y for x,y in zip(a,b)),Polynomial([0.]))


def spectrum_rows(Y,s,leg,t,tau,g0,eta,cap):
    T,I,n,b=frame_at(Y);n0=axes(s)[2];w=clock(s,leg,t);_,g,B=potential(Y[None,0],s);g=g[0]
    nw=n@n0;u=[line(v,-w*nw*d) for v,d in zip(n,g)]
    nu=addv(u,u);G=np.linalg.det(I)
    dt=w*(T@g)[:,None]*n0
    tangents=[[line(x,d) for x,d in zip(r,q)] for r,q in zip(T,dt)]
    i0,i1,i2=(addv(tangents[i],tangents[j]) for i,j in PAIR)
    q=w*nw*T@B[0]@T.T;b0,b1,b2=(line(b[i,j],q[i,j]) for i,j in PAIR)
    H=i2*b0-2*i1*b1+i0*b2;K=b0*b2-b1*b1;z=tau/cap
    D=G*nu**2+z*z*K
    rows=[4*G**2*nu**3-z*z*H**2,D,D**2-z*z*nu*H**2]
    for sign,target in ((1.,1.-eta),(-1.,1.+eta)):
        a,b,c=[sign*(v-target*g0[i,j]) for v,(i,j) in zip((i0,i1,i2),PAIR)]
        rows.extend((a+c,a*c-b*b))
    return rows


_NODES,_WTS=leggauss(6)
def remainder(source,d,s):
    # Exact along each polynomial segment in ideal arithmetic, including the compact support crossings.
    axes2=axes(s)[:2];u=axes2@(source-s['center']);v=axes2@d;r=s['radius']
    A=v@v;B=2*u@v;C=u@u-r*r;dis=B*B-4*A*C
    stops=[0.,1.]
    if A>0 and dis>0:
        root=np.sqrt(dis);q=-.5*(B+np.copysign(root,B))
        sols=(q/A,C/q) if q else (-B/(2*A),)
        stops.extend(float(z) for z in sols if 0<z<1)
    out=0.;stops=sorted(set(stops))
    for a,b in zip(stops[:-1],stops[1:]):
        t=(a+b+(b-a)*_NODES)/2
        X=source+t[:,None]*d
        _,_,H=potential(X,s)
        out+=(b-a)/2*np.dot(_WTS*(1-t),np.einsum('i,nij,j->n',d,H,d))
    return out


def ordered_ball(Y,Z,s,leg,t,tau):
    _,_,N,_=frame_at(Y);n=axes(s)[2];w=clock(s,leg,t);d=Z[0]-Y[0]
    _,g,_=potential(Y[None,0],s);g=g[0];r=remainder(Y[0],d,s)
    df=g@d+r
    chord=[line(x,w*u*df) for x,u in zip(d,n)]
    U=[line(x,-w*(N@n)*z) for x,z in zip(N,g)]
    return addv(chord,chord)**2*addv(U,U)-4*tau*tau*line(N@d,w*(N@n)*r)**2


def mapped_point(x,s,leg):
    if s['leg']!=leg or s['fixed_end']:return x
    f=lambda u:Q.from_float(float(u))
    t=f(s['time']);r=f(s['time_radius'])
    mask=max(Q(0),1-((1-t)/r)**2)**3
    a=f(s['step'])*mask/t**2
    if not a:return x
    e=frame(tuple(s['pole']));u=[sum((v*(q-f(o)) for v,q,o in zip(row,x,s['center'])),I(0)) for row in e[:2]]
    B=[[f(v) for v in row] for row in s['matrix']]
    radius=f(s['radius'])
    h=1-(u[0].sq()+u[1].sq())*(1/radius**2)
    h=I(max(Q(0),h.a),max(Q(0),h.b))
    val=(B[0][0]*u[0].sq()+2*B[0][1]*u[0]*u[1]+B[1][1]*u[1].sq())*(a/2)*h*h*h*h
    return [box(z.a,z.b) for z in (q+v*val for q,v in zip(x,e[2]))]
