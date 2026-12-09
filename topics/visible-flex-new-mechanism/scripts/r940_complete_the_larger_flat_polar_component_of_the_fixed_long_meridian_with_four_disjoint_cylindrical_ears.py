"""Install an entire developable component of the fixed metric in its true saved angular chart."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import J,jvars,spline_of,step,pack,unpack
from r940_align_two_different_complete_meridian_lengths_at_both_real_arclength_ends import physical_price
from r940_local_elliptic_reflection_orbits_for_the_remaining_metric_defect import orbit_columns

def registered(s,u,knots,p,L0,L1):
    S,U=jvars(s,u)
    n=len(knots)-10
    R,T=[np.pad(a.reshape(n,-1),((3,3),(0,0))) for a in np.split(p,2)]
    th=U
    for k,coeff in enumerate(T.T):
        th=th+spline_of(S,BSpline(knots,coeff,3))*((2*k+2)*U).sin()
    x=L0*S
    for k,coeff in enumerate(R.T):
        x=x+spline_of(S,BSpline(knots,coeff,3))*(2*k*th).cos()
    return x+(L1-L0)*step(x,.040*L0,.90*L0),th

def ear(q,d,k,b):
    nodes,weights=np.polynomial.legendre.leggauss(16)
    nodes=(nodes+1)/2;weights=weights/2
    t=np.maximum(abs(q.v)-d,0.);sg=np.sign(q.v)
    x=t[:,None]*nodes;turn=k*x*x+b*x**3/.16
    ang=k*t*t+b*t**3/.16;ap=2*k*t+3*b*t*t/.16
    xp=sg*t*((np.cos(turn)-1)@weights);yp=t*(np.sin(turn)@weights)
    return q.lift(xp,np.cos(ang)-1,-sg*ap*np.sin(ang)),q.lift(yp,sg*np.sin(ang),ap*np.cos(ang))

def donor(y,th,L1,H,parameters):
    radius=.30+L1-y;d=(.30+.05*L1)/np.sqrt(2.)
    X=radius*th.cos();Z=radius*th.sin();Y=J(np.full_like(y.v,H))
    dx,dy=ear(X,d,*parameters[:2]);dz,dz_y=ear(Z,d,*parameters[2:])
    return pack([X+dx,Y+dy+dz_y,Z+dz])

def weld(world,face,y,L1,width):
    weight=step(y,.95*L1-width,.95*L1)
    return world+pack([weight*q for q in unpack(face-world)])

def audit(G,bank,A,checkpoint,oldcenters,k,L0,L1,out):
    p=checkpoint['comparison'];profile=checkpoint['radius_controls'];z=checkpoint['wide_world'];sh=checkpoint['profile']
    A.c=profile
    W=G.world(sh,z);old=physical_price(W,G.s,G.u,A,k,p,profile)
    if abs(old[:,:2].max()-.21389787697960438)>3e-10:raise ArithmeticError('329 parent changed')
    y,th=registered(G.s,G.u,k,p,L0,L1);H=A.H+z[0];flat=y.v>=.95*L1
    initial=old.max(0);trials=[]
    for scale in (1.,.875,.75,1.125,.5,0.):
        face=donor(y,th,L1,H,sh*scale)
        for width in (.12,.19,.28,.42,.58,.73):
            w=weld(W,face,y,L1,width);val=physical_price(w,G.s,G.u,A,k,p,profile)
            worst=val.max(0);loc=np.argmax(val,axis=0)
            score=max(0.,max(worst[2:5])-1.,worst[5]+.025)*10+max(worst[:2])
            trials.append(dict(width=width,scale=scale,maxima=worst.tolist(),full_flat_gram=float(np.max(abs(val[flat,:2]))),worst_depth=y.v[loc].tolist(),score=score))
    valid=[r for r in trials if max(r['maxima'][2:5])<.9995 and r['maxima'][5]<-.025 and r['full_flat_gram']<5e-12]
    sel=min(valid or trials,key=lambda z:(z['score'],-z['scale'],z['width']))
    print('FULL_FIXED_FLAT_COMPONENT',json.dumps(dict(parent=initial.tolist(),number_of_feasible=len(valid),selected=sel,physical_R=.30+.05*L1,square_threshold=(.30+.05*L1)/np.sqrt(2.))),flush=True)
    np.savez_compressed(out/'enlarged-exact-physical-polar-component.npz',shape=sh*sel['scale'],width=sel['width'],L0=L0,L1=L1,H=H,comparison=p,knots=k,reference_radius_controls=profile)
    del W,y,th,old
    independent=bank(247,251,.217);independent.columns.extend(orbit_columns(independent.s,independent.u,oldcenters))
    w=independent.world(sh,z);y,th=registered(independent.s,independent.u,k,p,L0,L1)
    field=weld(w,donor(y,th,L1,H,sh*sel['scale']),y,L1,sel['width'])
    vv=physical_price(field,independent.s,independent.u,A,k,p,profile)
    print('INDEPENDENT_LARGER_POLAR_COMPONENT',vv.max(0).tolist(),'full_flat_gram',float(np.max(abs(vv[y.v>=.95*L1,:2]))),'worst_points',np.c_[independent.s[np.argmax(vv,axis=0)],independent.u[np.argmax(vv,axis=0)]].tolist(),flush=True)
    Path(out/'selected-component-and-global-working-banks.json').write_text(json.dumps(dict(trials=trials,selected=sel,independent=vv.max(0).tolist())))
