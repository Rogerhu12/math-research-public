"""Literal C2 ring retraction columns and the original R796 Cartesian position.

Only the three registered displacements are interpolated. The original material
field, source and prescribed positions, and the two centre translations retain
their own physical definitions. The two sides below are actual angular halves,
each expressed in the coordinates of the first by its original fixed isometry.
"""
import numpy as np
from scipy.interpolate import BSpline, CubicSpline, make_interp_spline

import r796_complete_cartesian_position as parent
import r802_whole_ring_physical_seeds as seed


EXTRA = 5
AXES = np.array([1.,-1.,-1.])
DER = parent.DER


def split(q):
    if len(q)<EXTRA:
        raise ValueError('incomplete R802 actual control vector')
    return q[:-EXTRA],q[-EXTRA:]


def extend(q, degree, half):
    old, new=split(np.asarray(q))
    n=parent.count(degree,half)
    if len(old)>n:
        raise ValueError('R802 cannot discard any already present native control')
    return np.r_[old,np.zeros(n-len(old)),new]


def table(build, paid, phase, level, ref, idof):
    # Both GN stages use the same geometric correction space. Only the explicit
    # independent representation refinement changes these physical splines.
    mesh=paid.get('r802_two_real_registration_meshes',[level,ref],
                  lambda:(seed.radial_mesh(build,5,level*ref),seed.angle_mesh(build,5,level*ref)))
    ell,sigma=mesh;sid=idof(sigma);rid=idof(ell)
    name='r802_measured_original_and_pitched_registration'
    rows=[]
    for e in ell:
        k=[phase,float(e).hex(),sid]
        data=paid.get(name,k,lambda e=e:seed.sample_registered(build,phase,float(e),sigma))
        rows.append(data['positions'])
    # Dimensions: original ell, original sigma, world coordinate, physical column.
    f=np.stack(rows).transpose(0,2,3,1)
    seam=np.max(np.abs(f[:,-1]-AXES[None,:,None]*f[:,0]),axis=(0,1))
    if not np.isfinite(f).all() or not np.isfinite(seam).all() or np.max(seam)>5.e-9:
        raise ArithmeticError('R802 sampled full winding/half-turn mismatch')
    if np.max(abs(f[[0,-1]]))!=0.:
        raise ArithmeticError('R802 physical boundary corrections must be exactly zero at both radial ends')
    return dict(ell=ell,sigma=sigma,nodal=f[:,:-1],angular_seam_values=seam,
                material_labels=[rid,sid],refinement=ref,phase=float(phase))


def freeze_radial(rep):
    raw=rep['nodal']
    endpoints=[(1,np.zeros_like(raw[0])),(2,np.zeros_like(raw[0]))]
    spline=make_interp_spline(rep['ell'],raw,k=5,bc_type=(endpoints,endpoints),axis=0)
    info={k:v for k,v in rep.items() if k!='nodal'}
    return dict(**info,knots=spline.t,coefficients=spline.c,order=spline.k)


def eval_splines(rep, e, s):
    r=rep['ell'];axis=rep['sigma'];half=axis[-1]
    e=np.asarray(e,float);s=np.asarray(s,float)
    out=np.zeros((6,len(e),len(s),3,3))
    ix=np.flatnonzero((e>r[0]) & (e<r[-1]))
    if not len(ix):
        return out
    if np.min(s)<0. or np.max(s)>half:
        raise ValueError('R802 working-angle labels must be in the original first half')
    # Quintic interpolation plus zero 1- and 2-jets at both radial ends.
    # Angular cubics have the actual periodic or anti-periodic continuation.
    radial=BSpline(rep['knots'],rep['coefficients'],rep['order'],extrapolate=False,axis=0)
    doubled=np.r_[axis[:-1],half+axis[:-1],2.*half]
    byrd={}
    for rd in range(3):
        u=radial(e[ix],nu=rd)
        values=np.concatenate((u,AXES[None,None,:,None]*u,u[:,:1]),axis=1)
        byrd[rd]=CubicSpline(doubled,values,axis=1,bc_type='periodic')
    for j,(rd,sd) in enumerate(DER):
        out[j,ix]=byrd[rd](s,nu=sd)
    return out


def columns(rep,e,s,phase):
    extra=np.zeros((6,len(e),len(s),3,EXTRA))
    extra[...,:3]=eval_splines(rep,e,s)
    d=seed.centre_motion(e,phase)
    for i,rd in ((0,0),(1,1),(3,2)):
        extra[i,:,:,1,3]=d[rd,:,None]
        extra[i,:,:,2,4]=d[rd,:,None]
    return extra


def evaluate(sample,spec,degree,q,extra,side,second=True):
    if side not in (-1,1):
        raise ValueError('unknown real angular half')
    base,new=split(np.asarray(q))
    result=parent.evaluate(sample,spec,degree,base,second)
    # The second half is expressed after its half-turn back to the first frame.
    # A genuine translation of the entire ring reverses in these coordinates.
    weights=new.copy();weights[3:]*=side
    count=6 if second else 3
    return result+np.einsum('lrscj,j->lrsc',extra[:count],weights,optimize=True)


def energy_and_tilt(build,sample,jet):
    """Actual finite witnesses only. Native analytic R798/R800 bounds are separate."""
    g=sample['source'];src=g['source']
    ell,s=g['ell'],g['sigma']
    first=(ell>=seed.START)&(ell<=seed.END)
    mid=2.+build.ring.LU/2.
    U=np.abs(s-mid)<=.26
    tilt=np.abs(jet[2,:,:,0]/g['h'])
    dv=jet[1]-src[1];dw=jet[2]-src[2]
    kc=build.ring.jets(s/build.ring.length)[3]
    angle,rate=seed.material.meridian.original(build,ell-seed.material.meridian.START)
    a=.5*np.trapezoid(np.einsum('rsc,rsc->rs',dv,dv)*np.maximum(-kc,0.)[None,:],s,axis=1)
    # Keep the whole first- and second-term density covariates, to expose grid errors.
    a=a[first]/np.cos(angle[first])
    b=.5*np.trapezoid(np.einsum('rsc,rsc->rs',dw,dw)/g['h'],s,axis=1)[first]
    b*=np.maximum(-rate[first]/np.cos(angle[first])**2,0.)
    return dict(half_integral=float(np.trapezoid(a+b,ell[first])),
                radial_densities=a,angular_densities=b,ell=ell[first],
                U_maximum_observed_slope=float(tilt[np.ix_((ell>=seed.START)&(ell<=.776-.174*.00025),U)].max()))
