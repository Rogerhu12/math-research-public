"""True normalized angular Hessian of the controlled old meridian vector on the two circular U windows."""
import numpy as np

import r765_implicit_u_hessian as implicit
import r765_paired_material as pair

model=pair.model
apply=model.weak.fields.apply
trans=model.weak.fields.trans


def product(left,right):
    a,az,azz=left;b,bz,bzz=right
    return a@b,az@b+a@bz,azz@b+2*az@bz+a@bzz


def axis(angle,der,sec,i):
    a,d=model.weak.fields.rotation(angle,i)
    dd=-a.copy();dd[:,i,i]=0.
    return a,der[:,None,None]*d,sec[:,None,None]*d+(der**2)[:,None,None]*dd


def base_hessian(build,phase,frame,pss):
    """Use the exact bulk rotation E Ry(Theta-theta0) E^T Rx(psi)."""
    ell=model.space.ell_data(frame.r)[0]
    if np.any((ell<model.moments.START)|(ell>=model.old.FLAT_START)):
        raise ValueError('expected a true source meridian, before the rigid vertical end')
    per=build.ring.length
    unique,rev=np.unique(frame.s,return_inverse=True)
    gm,T0,N0,k0,_=build.ring.jets(unique)
    T0,N0,k=T0[rev],N0[rev],k0[rev]
    _,info=model.axial_jet(build,phase,ell,frame.s,build.r760_small)
    th,_,o,_,ps,T,N,_,_,ts=info
    psi=np.arctan2(np.einsum('ij,ij->i',T,N0),np.einsum('ij,ij->i',T,T0))
    ps=per*ps;ts=per*ts
    pss=pss[rev]
    thss=np.zeros_like(th);yp_ss=np.zeros_like(th)
    if 0.<phase<=.08:
        inside=ell<=model.weak.FILLET_START
        c,b,a=pss[inside].T;oo=o[inside];gg=oo/.16
        thss[inside]=per**2*(c*oo+b*gg**2);yp_ss[inside]=per**2*a*gg
    E=np.zeros((len(th),3,3));E[:,0,0]=1.;E[:,1:,1]=T;E[:,1:,2]=N
    Et=np.zeros_like(E);Et[:,1:,1]=N;Et[:,1:,2]=-T
    Ett=-E.copy();Ett[:,0,0]=0.
    omega=per*k+ps
    ej=E,omega[:,None,None]*Et,(omega**2)[:,None,None]*Ett+yp_ss[:,None,None]*Et
    parts=product(product(product(ej,axis(th-o,ts,thss,1)),
                           tuple(trans(v) for v in ej)),axis(psi,ps,yp_ss,0))
    d0=np.max(abs(parts[0]-frame.base));d1=np.max(abs(parts[1]-frame.bs))
    if not np.isfinite([d0,d1]).all() or max(d0,d1)>3.e-9:
        raise ArithmeticError('analytic U rotation does not match the actual stored R760 coframe')
    return parts,o,T0,N0,per*k


def chebyshev(t,t1,t2,degree):
    ans=[(np.ones_like(t),np.zeros_like(t),np.zeros_like(t)),(t,t1,t2)]
    for i in range(1,degree):
        a,b,c=ans[-1];x,y,z=ans[-2]
        ans.append((2*t*a-x,2*(t1*a+t*b)-y,2*(t2*a+2*t1*b+t*c)-z))
    return ans


def basis_hessian(build,frame):
    """All original right-Euler controls on the U. Angular edge controls vanish on an open set."""
    gamma,T,N,k,ks=build.ring.jets(frame.s);per=build.ring.length;ub=build.profile.ub
    if np.any(ks!=0.):raise ValueError('circular basis Hessian called on a varying-curvature U end')
    base=gamma-ub*N-build.ring.origin
    ds=(per*(1.+k*ub))[:,None]*T
    dss=(per**2*k*(1.+k*ub))[:,None]*N
    bnorm=np.linalg.norm(base,axis=1)
    direction=base/bnorm[:,None]
    tangent=np.column_stack((-direction[:,1],direction[:,0]))
    ph1=np.sum(ds*tangent,axis=1)/bnorm
    ph2=(np.sum(dss*tangent,axis=1)-2*np.sum(ds*direction,axis=1)*ph1)/bnorm
    xy=frame.r[:,None]*direction
    xys=(frame.r*ph1)[:,None]*tangent
    xyss=(frame.r*ph2)[:,None]*tangent-xy*(ph1**2)[:,None]
    tables=[chebyshev(xy[:,i],xys[:,i],xyss[:,i],frame.degree) for i in (0,1)]
    tags=model.shoulders.tags(frame.degree);env=frame.B[:,tags.index(('core',0,0))]
    out=np.zeros_like(frame.B)
    for j,t in enumerate(tags):
        if t[0]=='core':
            x,dx,ddx=tables[0][t[1]];y,dy,ddy=tables[1][t[2]]
            out[:,j]=env*(ddx*y+2*dx*dy+x*ddy)
            continue
        if t[0]=='ring':mode=t[2]
        elif t[0]=='release' and t[3][0]=='mode':mode=t[3][1]
        elif t[0] in ('release','pulse','actual_native_w_flank'):
            if np.any(frame.B[:,j]!=0) or np.any(frame.Bs[:,j]!=0):
                raise ValueError('an excluded R760 edge column is active on a purported circular U')
            continue
        else:raise ValueError('unrecognized actual R760 rotation column')
        out[:,j]=-(2*np.pi*mode)**2*frame.B[:,j]
    return out


def radial_jets(build,phase,frame,q,pss):
    base,o,T,N,k=base_hessian(build,phase,frame,pss)
    coeff=np.asarray(q).reshape(-1,3)
    if np.any(coeff):
        a,az,azz=(b@coeff for b in (frame.B,frame.Bs,basis_hessian(build,frame)))
        for i in range(3):base=product(base,axis(a[:,i],az[:,i],azz[:,i],i))
    co=np.cos(o);si=np.sin(o)
    L=np.column_stack((co,-si[:,None]*N))
    Ls=np.column_stack((np.zeros(len(k)),(si*k)[:,None]*T))
    Lss=np.column_stack((np.zeros(len(k)),(si*k**2)[:,None]*N))
    m,z,zz=base
    current=(apply(m,L),apply(z,L)+apply(m,Ls),apply(zz,L)+2*apply(z,Ls)+apply(m,Lss))
    previous=pair.twist.original_from_local(frame,*pair.physical_parts(frame,q))
    _,er,err=model.space.ell_data(frame.r)
    value,_,der=pair.unit_radial(previous,er,err)
    defect=max(np.max(abs(current[0]-value)),np.max(abs(current[1]-der)))
    if not np.isfinite(defect) or defect>3.e-9:
        raise ArithmeticError('original true radial vector/derivative disagrees with the two-jet construction')
    return current
