"""Signed radial, mixed and angular strains at co-moving raw labels on the two R938 Cartesian cores."""
from contextlib import contextmanager
from functools import lru_cache
from fractions import Fraction as Q
from math import comb
from unittest.mock import patch
import numpy as np
from scipy.optimize import brentq
from r859_material_two_jets_with_variations import Jet,variable
from r938_cartesian_circumference_on_the_second_buffered_bridge import MID,World,clip,seam,radius_jet
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import (
    N,NROOT,DEG,PHI,YGRID,ZERO,L,LABELS,columns,base,bank,seed_coefficients,real_table)
from r938_two_buffered_spaces_without_the_retired_R924_reference import E,L1,L2,EXTENSION,RING_END,CENTERS,DEN


def add(x,y):return tuple(a+b for a,b in zip(x,y,strict=True))


def times(x,y):
    a,b,c,d=x;u,v,w,z=y
    return a*u,b*u+a*v,c*u+a*w,d*u+b*w+c*v+a*z


def scale(x,c):return tuple(c*v for v in x)


def power(x,k):
    a,b,c,d=x
    f=a**k;fp=k*a**(k-1)
    return f,fp*b,fp*c,fp*d+k*(k-1)*a**(k-2)*b*c


def coefficients(x,deg,mode=None):
    result=[]
    for j,a in enumerate(x):
        a=np.broadcast_to(a,(a.shape[0],N,*a.shape[2:]))
        fft=np.fft.rfft(a,axis=1)[:,:deg+1].copy()/N
        if mode is not None:fft[:,0]=mode if j==0 else 0.
        result.append(fft)
    return tuple(result)


def evaluate(coeff,y,order=0):
    k=np.arange(1,coeff[0].shape[1])
    trig=np.exp(1j*y[:,None]*k[None,:])
    if order==-1:t=(trig-1)/(1j*k)
    else:t=trig*(1j*k)**order
    result=[]
    for c in coeff:
        z=2*np.einsum('ak,ik...->ia...',t,c[:,1:],optimize=False).real
        if order==-1:z+=y[None,:,None,None]*c[:,:1].real
        if order==0:z+=c[:,:1].real
        result.append(z)
    return tuple(result)


def one(a,da):
    a=np.asarray(a);da=np.asarray(da)
    return a,da,np.zeros_like(a),np.zeros_like(da)


def jet_data(j,n):
    return tuple(np.broadcast_to(j.at(d,0),(n,1)).reshape(n,1,1,1) for d in (0,1))


def tensor_weights(arc,u,div,jac_order):
    """Return shape derivative of raw angular tangent and its material radial derivative."""
    n=len(arc.value);y=YGRID
    angles=np.array([-np.sin(y),np.cos(y),-2*np.sin(2*y),2*np.cos(2*y)])
    out=np.zeros((n,N,3,jac_order));rad=np.zeros_like(out)
    gate=64*u**3*(1-u)**3
    for j in range(3):
        b=gate*comb(2,j)*u**j*(1-u)**(2-j)/div
        v,du=jet_data(b,n)
        for m,ang in enumerate(angles):
            for k in range(3):
                h=12*j+3*m+k
                out[:,:,k,h]=v[:,:,0,0]*ang
                rad[:,:,k,h]=du[:,:,0,0]*ang
    return out,rad


def centers(arc,u,value,multiplier=1.):
    n=len(arc.value);g=64*u**3*(1-u)**3;vals=np.zeros((n,1,3,1));dv=np.zeros_like(vals)
    J=np.zeros((n,1,3,45));Ju=np.zeros_like(J)
    for j in range(3):
        h=multiplier*g*comb(2,j)*u**j*(1-u)**(2-j);b,bt=jet_data(h,n)
        for k in range(3):
            vals[:,:,k,0]+=b[:,:,0,0]*value[3*j+k];dv[:,:,k,0]+=bt[:,:,0,0]*value[3*j+k]
            J[:,:,k,36+3*j+k]=b[:,:,0,0];Ju[:,:,k,36+3*j+k]=bt[:,:,0,0]
    return vals,dv,J,Ju


def projected(p):
    # The exact differentiated operations of the finite field: 128 uniform raw samples,
    # the shared 20-mode fourth root and its 40-mode positive square.
    eps=2.**-30
    raw=tuple(v.sum(axis=2,keepdims=True) for v in times(p,p))
    root=power((raw[0]+eps**2,*raw[1:]),.25)
    root=evaluate(coefficients(root,NROOT),YGRID)
    square=times(root,root);square=(square[0]+eps,*square[1:])
    mean=tuple(v.mean(axis=1,keepdims=True) for v in square)
    inv=power(mean,-1)
    return coefficients(times(square,inv),2*NROOT,1.),coefficients(scale(times(p,inv),eps+np.sqrt(1+eps**2)),DEG,0.)


def axis_rotate(v,G):
    # G/Gt have dimensions radial x Cartesian output x local input.
    apply=lambda M,x:np.einsum('ikm,iamj->iakj',M,x,optimize=False)
    g,gt=G
    return apply(g,v[0]),apply(g,v[1])+apply(gt,v[0]),apply(g,v[2]),apply(g,v[3])+apply(gt,v[2])


def signed_rows(p,D,center,G,raw_y,clock,target_d):
    rho,tangent=projected(p)
    marker=evaluate(rho,raw_y,-1);density=evaluate(rho,raw_y)
    if np.min(density[0])<=0 or not np.isfinite(density[0]).all():raise ArithmeticError('nonpositive actual angular density')
    curve=evaluate(tangent,raw_y,-1);ty=evaluate(tangent,raw_y)
    if G is not None:curve,ty=axis_rotate(curve,G),axis_rotate(ty,G)
    W=add(center,times(D,curve));Wtheta=times(D,ty)
    material_theta=times(Wtheta,power(density,-1))
    # P_u is the radial derivative at fixed raw theta. Its shape derivative is P_uj.
    X=(W[1]-marker[1]*material_theta[0])/clock
    JX=(W[3]-marker[3]*material_theta[0]-marker[1]*material_theta[2])/clock
    V=material_theta[0]/target_d;JV=material_theta[2]/target_d
    dot=lambda a,b:np.sum(a*b,axis=2)
    rows=np.stack((dot(X,X)-1.,dot(X,V),dot(V,V)-1.),axis=2)[...,0]
    jac=np.stack((2*dot(X,JX),dot(X,JV)+dot(V,JX),2*dot(V,JV)),axis=2)
    if not np.isfinite(rows).all() or not np.isfinite(jac).all():raise ArithmeticError('nonfinite registered Gram variation')
    # The physical P_u/clock is retained to test the fixed-raw vs fixed-material distinction.
    return rows,jac,PHI+marker[0][:,:,0,0],W[0][:,:,:,0],density[0][:,:,0,0],density[2][:,:,0,:],(clock*target_d)[:,0,0,0],W[2]-material_theta[0]*marker[2]


def first_inputs(s,port,values):
    sr=columns(s);_,seed,_=seed_coefficients(sr,columns(np.zeros(36)),None);n=len(s)
    y=np.broadcast_to(YGRID,(n,N));src=[real_table(v,y) for v in seed]
    ar=variable(s[:,None],(1,0,0));u=clip((ar-float(E))/float(L1-2*E))
    ds,dus=tensor_weights(ar,u,Jet(1.),45)
    q=values[:36];p=np.stack([h.at(0,0) for h in src],axis=2)+np.einsum('iakj,j->iak',ds[:,:,:,:36],q)
    pt=np.stack([np.broadcast_to(h.at(1,0),y.shape) for h in src],axis=2)+np.einsum('iakj,j->iak',dus[:,:,:,:36],q)
    g,D,G,_,_,_=base(sr)
    center_idx=[port.names.index(c) for c in CENTERS[:9]]
    ct=centers(ar,u,values[center_idx])
    coord=lambda j:np.stack([np.broadcast_to(h.at(j,0),(n,1)) for h in g],axis=2)[:,:,:,None]
    ct=(ct[0]+coord(0),ct[1]+coord(1),ct[2],ct[3])
    frames=[np.stack([np.stack([np.broadcast_to(h.at(j,0),(n,1))[:,0] for h in row],axis=-1)
                          for row in G],axis=1) for j in (0,1)]
    dj=one(*jet_data(D,n))
    return (p[:,:,:,None],pt[:,:,:,None],ds,dus),dj,ct,frames,np.ones((n,1,1,1)),dj[0]


def middle_inputs(t,port,values,a,transition=False):
    n=len(t);world=port.world;N0=len(MID);slabels=port.names[:-N0]
    original=values[:-N0].copy();ix=[slabels.index(c) for c in CENTERS[9:]]
    # A Cartesian center shift has no angular derivative and its term is added to the anchor below.
    cv=original[ix].copy();original[ix]=0.
    raw,_=world.unregistered(t,np.mod(PHI+YGRID,2*np.pi),a,slabels,original,np.zeros_like(original),0.,None)
    ar=world.clock.at(variable(t[:,None],(1,0,0)))-float(RING_END)
    if not transition and not np.all((ar.value>float(E)+.04)&(ar.value<float(L2)-.05)):
        raise ValueError('raw chart may only replace the inverse in the genuine normalized middle core')
    u=clip((ar-float(E))/float(L2-E));D=radius_jet(world.law.law.bridges[1],ar);dj=one(*jet_data(D,n))
    pos=one(raw[0][:,:,:,None],raw[1][:,:,:,None])
    pc=coefficients(pos,DEG)
    py=times(evaluate(pc,YGRID,1),power(dj,-1))
    dc,dcu=tensor_weights(ar,u,D,45);q=values[-36:]
    p=py[0][:,:,:,0]+np.einsum('iakj,j->iak',dc[:,:,:,:36],q)
    pt=py[1][:,:,:,0]+np.einsum('iakj,j->iak',dcu[:,:,:,:36],q)
    origin=evaluate(pc,np.array([0.]))
    cen=centers(ar,u,cv,seam((ar-float(E))/.04))
    center=(origin[0]+cen[0],origin[1]+cen[1],cen[2],cen[3])
    # The physical m,D come from both exact point enclosures, including the real positive time clock.
    target=[]
    for v in t:
        m,d=world.law.law.bound(Q.from_float(float(v)),Q.from_float(float(v)))
        target.append(((m.lo+m.hi)/(2*DEN),(d.lo+d.hi)/(2*DEN)))
    m,d=np.asarray(target,float).T
    return (p[:,:,:,None],pt[:,:,:,None],dc,dcu),dj,center,None,m[:,None,None,None],d[:,None,None,None]


@contextmanager
def cache_existing_middle_world():
    original=World.unregistered
    @lru_cache(maxsize=32)
    def cached(world,t,p,a,names,q,d,da):
        return original(world,np.frombuffer(t,'<f8'),np.frombuffer(p,'<f8'),a,list(names),
                        np.frombuffer(q,'<f8'),np.frombuffer(d,'<f8'),da,None)
    def get(world,t,p,a,names,q,d,da,cert):
        if cert is not None:return original(world,t,p,a,names,q,d,da,cert)
        return cached(world,columns(t),columns(p),float(a),tuple(map(tuple,names)),columns(q),columns(d),float(da))
    with patch.object(World,'unregistered',get):yield
    cached.cache_clear()


def measure(side,radial,theta,port,values,a,with_columns=True):
    if side=='first':p,D,c,G,m,d=first_inputs(radial,port,values)
    elif side=='middle':p,D,c,G,m,d=middle_inputs(radial,port,values,a)
    else:raise ValueError('unknown buffered component')
    if not with_columns:
        p=(p[0],p[1],np.zeros_like(p[0]),np.zeros_like(p[1]))
        c=(c[0],c[1],np.zeros_like(c[0]),np.zeros_like(c[1]))
    return signed_rows(p,D,c,G,theta,m,d)


def nodes(port,side,j):
    if side=='first':
        l=float(L1);bridge=port.world.law.law.bridges[0]
        r=np.unique(np.r_[np.linspace(.012,l-.012,(12,17)[j]),[float(x) for x in bridge.knots if .01<float(x)<l-.01]])
    else:
        bridge=port.world.law.law.bridges[1];l=float(L2)
        r=np.unique(np.r_[np.linspace(.043,l-.052,(10,14)[j]),[float(x) for x in bridge.knots if .042<float(x)<l-.051]])
        r=np.array([brentq(lambda t:float(port.clock.at(Jet(t)).value)-float(RING_END)-x,
                           0.,1.,xtol=3.e-15) for x in r])
    theta=2*np.pi*(np.arange((20,31)[j])+(.317 if j else 0.))/(20,31)[j]
    return r,theta


def fixed_position_columns(t,p,port,values,a):
    from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import inverse,solve_angle
    st=port.clock.at(variable(np.array([[t]]),(1,0,0)));s=float(st.value[0,0])
    out=np.zeros((3,90));p=np.asarray([p],float);ts=np.asarray([t],float)
    s1=s-float(EXTENSION);s2=s-float(RING_END)
    if float(E)<s1<float(L1-E):
        ss=np.array([s1]);theta=inverse(columns(ss),columns(values[:36]),columns(p))[0][0]
        out[:,:45]=measure('first',ss,theta,port,values,a)[-1][0,0]
    elif float(E)<s2<float(L2):
        world=port.world;shape=tuple(map(tuple,port.names));ar=st-float(RING_END)
        D,rho,_,_,_=world.middle_bank(columns(ts),float(a),shape,columns(values),columns(np.zeros_like(values)),0.)
        y=solve_angle(rho,p)[0][0];pf,D,cen,G,m,d=middle_inputs(ts,port,values,a,True)
        fixed=signed_rows(pf,D,cen,G,y,m,d)[-1][0,0]
        w=float((seam((ar-float(E))/.04)*seam((float(L2)-ar)/.05)).value[0,0])
        # The finite unregistered transition contains none of the 36 extra raw modes.
        # Both summands share the same physical center translation after the real left hard extension.
        out[:,45:81]=w*fixed[:,:36];out[:,81:]=fixed[:,36:]
    return out
