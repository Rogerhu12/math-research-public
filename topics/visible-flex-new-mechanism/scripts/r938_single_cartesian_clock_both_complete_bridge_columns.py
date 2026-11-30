"""Simultaneous raw and registered angle derivatives for the two hard-end Cartesian fields."""
from functools import lru_cache
import numpy as np
from r859_material_two_jets_with_variations import variable
from r938_vectorized_registered_angular_core_gram_variations import add,times,scale,power,coefficients,evaluate
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import N,NROOT,YGRID,PHI,columns
from r938_hard_end_cartesian_fields_with_one_positive_clock import (
    base_field,variable_modes,radius,limits,cutoff_s,E,L1,L2)


@lru_cache(maxsize=32)
def fixed_inputs(world,arm,skey,pkey,a):
    s=np.frombuffer(skey,'<f8');p=np.frombuffer(pkey,'<f8');shape=(len(s),len(p))
    ss=variable(s[:,None],(1,0,0));theta=variable(p[None,:],(0,1,0))
    raw=base_field(world,arm,ss,PHI+theta,a)
    z=[];dz=[]
    for i,j in ((0,0),(1,0),(0,1),(1,1)):
        z.append(np.stack([np.broadcast_to(v.at(i,j),shape) for v in raw],axis=2))
        dz.append(np.zeros((*shape,3,45)))
    for k,g in variable_modes(ss,theta,arm):
        for row,(i,j) in zip(dz,((0,0),(1,0),(0,1),(1,1)),strict=True):
            for axis in range(3):row[:,:,axis,k+axis]=np.broadcast_to(g.at(i,j),shape)
    return z,dz


def raw_values(world,arm,s,y,a,q,need):
    b,j=fixed_inputs(world,arm,columns(s),columns(y),float(a))
    v=[(base+np.einsum('iakj,j->iak',der,q))[...,None] for base,der in zip(b,j,strict=True)]
    return [(v[i],v[i+1],j[i] if need else np.zeros_like(v[i]),j[i+1] if need else np.zeros_like(v[i+1]))
            for i in (0,2)]


def constjet(j,s):
    vals=[np.broadcast_to(j.at(i,0),(len(s),1)).reshape(len(s),1,1,1) for i in (0,1)]
    return vals[0],vals[1],np.zeros_like(vals[0]),np.zeros_like(vals[1])


def measure(world,arm,s,y,a,q,need=True):
    ss=variable(s[:,None],(1,0,0));D=constjet(radius(world,arm,ss),s);w=constjet(cutoff_s(ss,arm),s)
    _,t=raw_values(world,arm,s,YGRID,a,q,need)
    t=times(t,power(D,-1))
    eps=2.**-30;sq=tuple(v.sum(axis=2,keepdims=True) for v in times(t,t))
    root=power((sq[0]+eps**2,*sq[1:]),.25)
    r=evaluate(coefficients(root,NROOT),YGRID);r2=times(r,r)
    hat=scale((r2[0]+eps,*r2[1:]),1/(eps+np.sqrt(1+eps**2)))
    mean=tuple(v.mean(axis=1,keepdims=True) for v in hat);inv=power(mean,-1)
    subone=lambda j:(j[0]-1.,*j[1:])
    plusone=lambda j:(j[0]+1.,*j[1:])
    dilation=plusone(times(w,subone(inv)))
    rho=coefficients(plusone(times(w,subone(times(hat,inv)))),2*NROOT,1.)
    marker=evaluate(rho,y,-1);density=evaluate(rho,y)
    if not np.isfinite(density[0]).all() or density[0].min()<=0:raise ValueError('invalid sampled angular clock')
    pos,tan=raw_values(world,arm,s,y,a,q,need)
    A,_=raw_values(world,arm,s,np.array([0.]),a,q,need)
    W=add(A,times(dilation,add(pos,scale(A,-1))))
    B=times(times(dilation,tan),power(density,-1))
    X=W[1]-marker[1]*B[0]
    Xj=W[3]-marker[3]*B[0]-marker[1]*B[2]
    V=B[0]/D[0];Vj=B[2]/D[0]
    dot=lambda u,v:np.sum(u*v,axis=2)
    R=np.stack((dot(X,X)-1.,dot(X,V),dot(V,V)-1.),axis=2)[...,0]
    J=np.stack((2*dot(X,Xj),dot(X,Vj)+dot(V,Xj),2*dot(V,Vj)),axis=2)
    if not np.isfinite(R).all() or not np.isfinite(J).all():raise ArithmeticError('nonfinite hard-end strain')
    return R,J,density[0][:,:,0,0],density[2][:,:,0,:],D[0][:,0,0,0],PHI+marker[0][:,:,0,0],W[0][:,:,:,0],W[2]-B[0]*marker[2]


def labels(world,arm,grid):
    l,r=limits(arm);width=(.17,.12)[arm]
    x=np.linspace(l,r,(13,22)[grid])
    knots=[float(t) for t in world.law.law.bridges[arm].knots if l<float(t)<r]
    return np.unique(np.r_[x,knots,l+width*np.array([.2,.5,.8,1.]),r-width*np.array([.2,.5,.8,1.])]),2*np.pi*(np.arange((24,37)[grid])+(.271 if grid else 0.))/(24,37)[grid]


def true_material_time(port,arm,s):
    from scipy.optimize import brentq
    from r859_material_two_jets_with_variations import Jet
    from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END
    origin=float((EXTENSION,RING_END)[arm])
    return brentq(lambda t:float(port.clock.at(Jet(t)).value)-origin-s,0.,1.,xtol=3.e-15)


def box_measure(port,q90,a,which,need):
    rows=[];columns0=[];peaks=[];peak_gradient=[];details=[];arms=[]
    for arm in (0,1):
        s,y=labels(port.world,arm,which);v=q90[45*arm:45*(arm+1)]
        R,J,rho,rhoj,D,phi,pos,_=measure(port.world,arm,s,y,a,v,need)
        width=np.empty(len(s));width[1:-1]=(s[2:]-s[:-2])/2;width[0]=(s[1]-s[0])/2;width[-1]=(s[-1]-s[-2])/2
        mass=width*D;w=np.sqrt((mass/mass.sum())[:,None]*rho/(3*len(y)))
        rows.append((w[:,:,None]*R).ravel())
        E0,F0,G0=np.moveaxis(R,-1,0);rad=(abs(E0+G0)+np.hypot(E0-G0,2*F0))*.5
        i,k=np.unravel_index(np.argmax(rad),rad.shape)
        mat=np.array([[E0[i,k],F0[i,k]],[F0[i,k],G0[i,k]]])
        lam,V=np.linalg.eigh(mat);idx=int(np.argmax(abs(lam)));u,b=V[:,idx]
        peaks.append(float(rad[i,k]))
        if need:
            ww=w[:,:,None,None]*(J+.5*R[:,:,:,None]*rhoj[:,:,None,:]/rho[:,:,None,None])
            x=np.zeros((R.size,90));x[:,arm*45:(arm+1)*45]=ww.reshape(-1,45);columns0.append(x)
            dx=np.zeros(90)
            dx[arm*45:(arm+1)*45]=np.sign(lam[idx])*(u*u*J[i,k,0]+2*u*b*J[i,k,1]+b*b*J[i,k,2])
            peak_gradient.append(dx)
        details.append(dict(arm=arm,s=float(s[i]),raw_theta=float(y[k]),material_phi=float(phi[i,k]),
                       relative_Gram=R[i,k].tolist(),position=pos[i,k].tolist(),peak=peaks[-1]))
        arms.append(dict(samples=[len(s),len(y)],s_min=float(s[0]),s_max=float(s[-1])))
    r=np.concatenate(rows)
    return r,np.concatenate(columns0) if need else None,dict(square=float(r@r),peak=max(peaks),individual=peaks,
        labels=details,grid=arms,peak_column=peak_gradient[int(np.argmax(peaks))].tolist() if need else [])


def check_peak(port,z,ix,grid,arm,record):
    from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
    from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN
    from fractions import Fraction as Q
    qq,a,b=unpack(z);values=port.split(qq)[-1]
    t=true_material_time(port,arm,record['s']);p=record['material_phi']%(2*np.pi)
    a0=port.meridians(np.asarray([t]),np.asarray([p]),a,values)['six'][:,0,0]
    m,d=port.world.law.law.bound(Q.from_float(float(t)),Q.from_float(float(t)))
    m=(m.lo+m.hi)/(2*DEN);d=(d.lo+d.hi)/(2*DEN)
    T=a0[1]/m;C=a0[2]/d
    R=np.array([T@T-1.,T@C,C@C-1.])
    er=float(np.linalg.norm(R-record['relative_Gram'])/max(1.,np.linalg.norm(R)))
    ep=float(np.linalg.norm(a0[0]-record['position']))
    if not np.all(np.isfinite([er,ep])) or er>8.e-6 or ep>5.e-7:raise ArithmeticError('different registered field at raw worst label')
    return dict(grid=grid,arm=arm,t=t,phi=p,six=a0.tolist(),true_m=m,true_D=d,relative_Gram=R.tolist(),
                position_error=ep,relative_Gram_error=er)
