"""Whole two-disk assembly reflected across the moving perpendicular bisector of its straight B-rim bridge."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import ctx

import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as native
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band

Q=band.Q
P=(Q(.99)*Q(3.2)).tanh()
PM=(Q(.99)*Q(3.21)).tanh()
QM=Q(.004)/Q(.3)*(Q(.3)*Q(.86)).tanh()
L=F(31,10)
T0=F(327,100)
MAX_X=F(33,10)


def bound(a,b):
    return band.box(a.lower(),b.upper())


def positive_primitive(u,e,rate,amp):
    """Enclosures for integral of (sqrt(1-amp^2 tanh^2), amp tanh) from 0 to u."""
    assert u>=0
    r=Q(rate); E=Q(e); t=Q(min(u,e))
    B=(1-amp*amp).sqrt()
    sh=(r*t).sinh()
    az=amp*(r*t).cosh().log()/r
    ax=(B*(B*sh).asinh()+amp*(amp*sh/(1+(B*sh)**2).sqrt()).atan())/r
    base=amp*(r*E).tanh();peak=amp*(r*(E+Q(.01))).tanh()
    width=Q(max(F(0),min(u-e,F(1,50))))
    tail=Q(max(F(0),u-e-F(1,50)))
    ax+=width*bound((1-peak*peak).sqrt(),(1-base*base).sqrt())+tail*(1-base*base).sqrt()
    az+=width*bound(base,peak)+tail*base
    return ax,az


def vec_norm(x,y,z):
    return (band.sq(x)+band.sq(y)+band.sq(z)).sqrt()


def caps_and_bridge_bounds():
    # r=1 is strict for the complete extended native graph and for cross-disk pairs.
    co=(1-P*P).sqrt();a,z=positive_primitive(T0,F(16,5),.99,Q(1))
    eta=co*a+P*z+Q(L/2)
    origin_n=Q(F(2,25))
    q=bound(-QM,QM)
    fmax=QM
    spanY=band.interval(F(-1),F(1))
    f=bound(Q(0),fmax)
    b=(1-q*q).sqrt()
    dmax=Q(0); imax=Q(0)
    for sign in (-1,1):
        for j in range(264):
            left=MAX_X*F(j,264);right=MAX_X*F(j+1,264)
            a0,z0=positive_primitive(left,F(16,5),.99,Q(1))
            a1,z1=positive_primitive(right,F(16,5),.99,Q(1))
            ax=sign*bound(a0,a1);zz=bound(z0,z1)+f
            # Overshoot only on [3.2,3.22]; the terminal constant continues exactly.
            p0=(Q(.99)*Q(min(left,F(16,5)))).tanh()
            p1=PM if (right>=F(16,5) and left<=F(161,50)) else (Q(.99)*Q(min(right,F(16,5)))).tanh()
            p=sign*bound(p0,p1)
            c=(1-p*p).sqrt();w=(1-(p*q)**2).sqrt()
            nx=-p*b/w;ny=-c*q/w;nz=c*b/w
            t=co*ax+P*zz-eta;n=-P*ax+co*zz-origin_n
            nt=co*nx+P*nz;nn=-P*nx+co*nz
            dmax=max(dmax,vec_norm(t,spanY,n).upper())
            imax=max(imax,vec_norm(t+nt,spanY+ny,n+nn).upper())
    # Every point of a cylindrical bridge generator, every normal, and both
    # offset generator endpoints are the same affine interpolation in R^3.
    # The centered norm therefore cannot exceed the two covering native bounds.
    D=2*dmax;I=2+2*imax
    assert D<Q(8.79) and I<Q(8.87)
    # A negative canonical inward sign on both attached halves has a simpler
    # obstruction at the two material origins, where N=(0,0,1).
    ext=Q(F(1011,1000))
    minus_pair=2*ext+2*(eta+ext*P)
    assert minus_pair>10*ext
    return dict(native_pairs=528,diameter_upper=str(D),union_of_inward_unit_balls_diameter_upper=str(I),
                rejected_other_inward_sign=str(minus_pair),axial_plane_offset_from_world_origin=str(eta),
                round_enclosure_center_transverse_coordinate=str(origin_n))


def continuum_separation():
    t=Q(.99);q=QM
    # At positive x the projection onto the true T direction is strictly increasing.
    # For negative x under the leftmost material extent, compare against its
    # partner +|x|, subtracting twice the axial projection of A_x.
    C=(1-P*P).sqrt()
    least_ax=(t*Q(3.22)).sinh().atan()/t
    left_margin=2*C*least_ax-(Q(MAX_X-T0)+P*q)
    assert left_margin>Q(.211)
    # Uniformly N.T = (b/W)sin(theta_*-theta(x)), with b/W<=1.
    # Overshoot of the clamp in its argument is at most .01.
    neg=t*Q(.01)
    ordinary=Q(L)-2
    opposed=Q(L)-1-neg-2
    assert ordinary>1 and opposed>Q(.08)
    return dict(negative_x_projection_margin=str(left_margin),opposing_native_point_distance_lower=str(Q(L)),
                signed_center_against_opposite_point_excess=str(ordinary),
                opposed_signed_center_distance_excess_above_two=str(opposed))


def marked(lam):
    a,z=positive_primitive(F(16,5),F(16,5),.99,lam)
    ax,az=positive_primitive(T0,F(16,5),.99,lam)
    s=lam*P;c=(1-s*s).sqrt()
    eta=c*ax+s*az+Q(L/2)
    return [a*s,eta-z*s,a*c]


def endpoint():
    a=marked(Q(1));b=marked(Q(F(1,50)))
    rms=vec_norm(*(v-w for v,w in zip(a,b)))
    # At the axial extremity the y=0 native point and its reflected copy
    # differ by 2*(eta-T.X). Use the two retained central-label points (-3.2,0).
    last=Q(F(1,50));p=last*P;c=(1-p*p).sqrt()
    ax,az=positive_primitive(F(16,5),F(16,5),.99,last)
    ex,ez=positive_primitive(T0,F(16,5),.99,last)
    span=2*(Q(L/2)+c*(ex+ax)+p*(ez-az))
    assert rms>Q(4.57) and span>Q(16)
    return dict(initial_three_orthogonal_material_modes=list(map(str,a)),
                terminal_three_orthogonal_material_modes=list(map(str,b)),
                marked_displacement_lower=str(rms),terminal_material_chord_lower=str(span))


def whole_jet(lam,s,y):
    # s=x+P f(y)-3.27 on the upper native; on the lower native it runs backwards.
    s,y=np.broadcast_arrays(np.asarray(s,float),np.asarray(y,float));s=s.ravel();y=y.ravel()
    p=np.tanh(.99*3.2);u=lam*p;c=np.sqrt(1-u*u);v=np.array([c,0,u])
    ax,z,*_=native.planar_generator(np.array([3.27]),3.2,.99,lam)
    C=np.array([ax[0],0,z[0]]);plane=C+1.55*v
    _,f,_,q,_,dq=native.planar_generator(y,.85,.3,.004/.3)
    by,bz,db,dz,ddb,ddz=native.planar_generator(y,.85,.3,.004/(.3*lam))
    lower=s>3.10
    k=np.where(lower,3.10-s,s)
    x=3.27+np.minimum(k,0)-p*f
    if np.any(x>3.27+1e-10):raise ValueError('native source')
    a,h,da,dh,dda,ddh=native.planar_generator(x,3.2,.99,lam)
    zero=np.zeros_like(s)
    # Source is A(x)+B(y). The cylinder keeps the evaluation at the cut
    # and continues affinely in its true common unit longitudinal direction.
    X=np.column_stack((a,by,h+bz))+np.maximum(k,0)[:,None]*v
    T=np.column_stack((da,zero,dh));H=np.column_stack((dda,zero,ddh))
    B=np.column_stack((zero,db,dz));BB=np.column_stack((zero,ddb,ddz))
    xv=-p*q;xxv=-p*dq;ds=np.where(lower,-1.,1.)
    W=np.stack([X,ds[:,None]*T,B+xv[:,None]*T,H,ds[:,None]*xv[:,None]*H,
                BB+(xv*xv)[:,None]*H+xxv[:,None]*T])
    if np.any(lower):
        W[0,lower]-=plane
        W[:,lower]-=2*np.einsum('ijk,k->ij',W[:,lower],v)[:,:,None]*v
        W[0,lower]+=plane
    return W


def audit():
    s,u=np.meshgrid(np.r_[np.linspace(-6.41,6.41,81),-.001,0,.001,3.099,3.10,3.101],
                    np.linspace(-.95,.95,41),indexing='ij')
    s=s.ravel();u=u.ravel();expected=None;err=0.;fd=0.;h=1e-5
    for lam in np.linspace(.02,1,11):
        W=whole_jet(lam,s,u);g=np.einsum('ink,jnk->nij',W[1:3],W[1:3])
        if expected is None:expected=g
        err=max(err,float(abs(g-expected).max()))
        for j,(a,b) in enumerate(((h,0),(0,h))):
            V=(whole_jet(lam,s+a,u+b)[:3]-whole_jet(lam,s-a,u-b)[:3])/(2*h)
            ref=W[[1,3,4] if j==0 else [2,4,5]];fd=max(fd,float(abs(V-ref).max()))
    assert err<3e-13 and fd<3e-6
    return dict(audit_per_phase=len(s),phases=11,gram_error=err,finite_difference_error=fd)


def main(out):
    ctx.prec=144;start=time.perf_counter();out.mkdir(exist_ok=True)
    report=dict(whole_initial=caps_and_bridge_bounds(),cross=continuum_separation(),
                endpoint=endpoint(),six_jet=audit(),seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('TRUE_REFLECTED_DISKS_AND_BRIDGE',json.dumps(report),flush=True)


if __name__=='__main__':main(Path(sys.argv[3]))
