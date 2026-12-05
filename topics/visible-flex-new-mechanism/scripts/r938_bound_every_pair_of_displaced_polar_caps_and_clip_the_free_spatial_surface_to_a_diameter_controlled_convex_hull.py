"""A convex hull of a free spatial ball and thickened analytic caps controls all pairwise distances."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from flint import arb
from scipy.optimize import minimize
from scipy.special import expit

import r938_preserve_the_true_polar_collar_speed_and_the_original_diameter_ball_when_transporting_a_displaced_hard_donor as carry
from r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets import a, Exact, scalar, product, inverse, multiply, narrow_gate


def enclosing_center(port,cut):
    t,u=np.meshgrid(np.linspace(0.,float(cut),13),np.arange(72)*2*np.pi/72,indexing='ij')
    xyz=port.samples(t,u)[0][0].reshape(-1,3)
    v=xyz[:,:2];s=(xyz*xyz).sum(axis=1)
    # For a horizontal center c, the maximum squared radius is |c|²+max(s−2v·c).
    def fun(c):return c[2]+c[:2]@c[:2]
    def jac(c):return np.r_[2*c[:2],1.]
    limits=dict(type='ineq',fun=lambda c:c[2]+2*(v@c[:2])-s,
                jac=lambda c:np.c_[2*v,np.ones(len(v))])
    ret=minimize(fun,[0.,0.,s.max()],jac=jac,constraints=[limits],method='SLSQP',
                 options=dict(ftol=1.e-12,maxiter=80))
    if not np.isfinite(ret.x).all():return np.zeros(3)
    return np.r_[np.round(ret.x[:2]*2**25)/2**25,0.]


def cell_pair_bound(chart,cut,n,m):
    q=2**24;xyz=[];errors=[];radii=0
    for i in range(n):
        t=a(cut)*a(Q(2*i+1,2*n))
        size=chart.S*(a(cut)/(2*n)+(a(cut)*a(Q(i+1,n))).sin()*arb.pi()/m)
        error=int(np.ceil(float((size*q).upper())))+6
        if not (size*a(q)+4<a(error)):
            raise ArithmeticError('Integer cell radius is insufficient')
        for j in range(m):
            p=chart.point(t,(2*j+1)*arb.pi()/m)
            c=[int(round(float((v*q).mid()))) for v in p]
            if not all(abs(v*q-k)<2 for v,k in zip(p,c)) or max(abs(k) for k in c)>3*q:
                raise ArithmeticError('Integer cap points lack verified coordinate enclosures')
            xyz.append(c);errors.append(error);radii=max(radii,error)
    P=np.asarray(xyz,dtype=np.int64);e=np.asarray(errors,dtype=np.int64)
    best=0
    # Both orderings of every azimuthal pair are included for the cap and its reflection.
    for sig in (-1,1):
        H=P*np.array([1,1,sig],dtype=np.int64)
        for i in range(0,len(P),24):
            v=P[i:i+24,None,:]-H[None,:,:]
            d2=(v*v).sum(axis=-1)
            # Maximal integer row bound is obtained at a radius bin, including every angular cell there.
            ds=d2.reshape(len(v),n,m).max(axis=2)
            ds=ds.max(axis=0) if np.all(e[i:i+len(v)]==e[i]) else ds
            if ds.ndim==1:
                bound=max(isqrt(int(x))+1+int(e[i]+e[j*m]) for j,x in enumerate(ds))
            else:
                bound=max(isqrt(int(x))+1+int(e[i+k]+e[j*m]) for k,row in enumerate(ds) for j,x in enumerate(row))
            best=max(best,bound)
    return Q(best,q),dict(radial=n,angular=m,cells=n*m,signs=2,max_cell_radius=str(Q(radii,q)),upper=str(Q(best,q)))


def certify(port,center,paid,o):
    exact=Exact(port)
    R,delta,goal=[Q(float(o[k])) for k in ('free_radius','padding','diameter_goal')]
    cut=Q(float(port.cut))+Q(float(o['cap_depth']))/Q(float(port.S))
    if not (a(cut)<arb.pi()/2 and abs(a(port.eta))+a(cut)<arb.pi()/2):
        raise ValueError('Cap outside the certified spherical distance chart')
    rem=a(142724)/100000+(a(float(center[0]))**2+a(float(center[1]))**2).sqrt()
    if center[2]!=0 or not rem<a(R)*a(float(o['lower_identity'])):
        raise ValueError('The entire reflected protected shoulder must fit the lower identity ball')
    if not paid['complete_cap_and_open_collar']['strict']:raise ValueError('Missing original whole-cap proof')
    upper=arb(paid['complete_cap_and_open_collar']['radius_upper']).upper()
    cross=(a(R+delta)+upper).upper()
    if not (cross<a(goal) and 2*R<goal):raise ValueError('A free-to-hard diameter budget is exhausted')
    cm=enclosing_center(port,cut);target=(goal-2*delta)/2
    # The floating proposal is rounded towards zero. The comparison to the exact dyadic target is checked separately.
    rf=np.nextafter(float(target),0.)
    if not Q(float(rf))<=target:raise ValueError('Cap-only ball target rounded upwards')
    cb=exact.bound(cut,cm,rf,o['depth'])
    res=dict(center=center.tolist(),cap_center=cm.tolist(),cap_ball=cb,free_diameter=str(2*R),
             lower_inside=str(rem),free_to_thick_cap=str(cross),pair_grids=[])
    if cb['strict']:
        pair=2*arb(cb['radius_upper']).upper()
    else:
        pair=None
        for n,m in o['pair_grids']:
            up,info=cell_pair_bound(exact,cut,n,m);res['pair_grids'].append(info)
            if pair is None or a(up)<pair:pair=a(up)
            if pair+2*a(delta)<a(goal):break
    res['thick_cap_pair_upper']=str((pair+2*a(delta)).upper())
    whole=max(a(2*R),cross,(pair+2*a(delta)).upper())
    res.update(upper=str(whole.upper()),strict=bool(whole<a(goal)))
    return res


def power(f,k):
    x=f[0]
    return scalar(f,x**k,k*x**(k-1),k*(k-1)*x**(k-2))


def smooth_clamp(f,temperature):
    z=f[0]/temperature;v=(f[0]-1.)/temperature
    p=expit(z);q=expit(v)
    # Integral of the difference of the two sigmoid functions.
    w=temperature*(np.logaddexp(0.,z)-np.logaddexp(0.,v))
    w=np.where(z>40.,1.+temperature*(np.logaddexp(0.,-z)-np.logaddexp(0.,-v)),w)
    return scalar(f,w,p-q,(p*(1-p)-q*(1-q))/temperature)


def project(W,s,u,L,beta,cap,center,o,recipe):
    R=o['free_radius'];delta=o['padding']
    P=cap.collar(s,u,L,beta,o['anchor_sample'])
    V=W.copy();V[0]-=center
    v0=V/R;v1=(W-P)/delta;dv=v1-v0
    C=lambda v:carry.constant(six,v)
    six=V[...,0]
    denom=carry.dot(dv,dv)+C(recipe['regularization']**2)
    opt=-product(carry.dot(v0,dv),inverse(denom))
    w=product(narrow_gate(s,L,recipe['start']),smooth_clamp(opt,recipe['temperature']))
    upper=narrow_gate(s,L,[1.-.0006/L,1.-.0002/L])
    w+=product(upper,C(1.)-w)
    v=v0+multiply(w,dv)
    radius=inverse(C(1./R)+(1./delta-1./R)*w)
    threshold=C(o['lower_identity'])+(recipe['free_identity']-o['lower_identity'])*narrow_gate(s,L,[.045,.42])
    t2=carry.dot(v,v);active=t2[0]>threshold[0]**2
    result=W.copy()
    if np.any(active):
        tv=power(t2[:,active],.5);floor=threshold[:,active];one=carry.constant(tv,1.)
        gap=tv-floor;den=one-floor
        ratio=product(gap,inverse(den))
        extent=floor+product(gap,power(one+power(ratio,4),-.25))
        correction=product(radius[:,active],product(extent,inverse(tv))-one)
        result[:,active]+=multiply(correction,v[:,active])
    return result,dict(active=int(active.sum()),total=int(active.size),
                       displacement=float(np.linalg.norm(result[0]-W[0],axis=-1).max()),
                       maximum_relative_radius=float(np.sqrt(np.max(t2[0]))))
