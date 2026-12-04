"""Bound the unique angular maximum on every moving nonround contracted cap rim."""
from fractions import Fraction as Q
from flint import arb
import numpy as np
import r938_enclose_the_inactivity_of_inserted_rolling_centers_over_the_two_full_registered_wide_rims as support
import r938_select_two_independent_mirror_support_sections_and_measure_their_complete_nonround_wide_surfaces as previous

def ar(x):return support.old.ar(Q.from_float(float(x)))
def upper(x):return str(support.old.outward(x,1))
def lower(x):return str(support.old.outward(x,-1))

def certify(S,H,angle,h,r,width,co,finite_rims,counts):
    s,H,angle,h,r,width=map(ar,(S,H,angle,h,r,width))
    a,b=angle+width/3,angle+width
    z=b.sin();d=b.cos();u=1-h;v=1-h*h
    # Bounds on all t in [a,b]. Compare radial and axial amplitudes with
    # the round contracted circle at exactly the same material angle.
    db=v*z*z/(2*d)
    da=s*u+r*db;da1=s*u*z/d+r*z*(v/d+db/d**2)
    da2=s*u/d**3+r*(v/d**3+3*db/d**4)
    db0=s*v*z**3/(6*d**2)+r*u*z
    db1=s*db/d+r*u;db2=s*v*z/d**4
    a0=s-r;a1=a0*z/d;a2=a0/d**3
    w0=b;w1=1/(2*d**2);w2=(1/d**2+2*z*z/d**4)/2
    dw=w0*u/h;dw1=w1*u/h;dw2=w2*u/h
    # e(psi/h), e'(psi/h) rotate by at most dw relative to the sphere.
    dcenter=da+(s-r)*dw+db0+s*u
    W1=w1/h;W2=w2/h
    dp0=da2*z*z+da1*z+da*W1**2+a0*(W1+w1)*dw1
    dp1=2*z*(da1*W1+a1*dw1)+da*W2+a0*dw2
    round0=a2*z*z+a1*z+a0*w1**2;round1=2*a1*z*w1+a0*w2
    dsecond=dp0+dp1+(round0+round1)*dw+db2*z*z+db1*z
    # The returned material chart uses the periodic quintic ordinates y=Nz/|Nh|.
    # Convexity of each B-spline evaluation certifies even slopes between its nodes.
    ybound=ar(max(float(np.max(abs(rim.data.c[:,0]))) for rim in finite_rims))
    finite_horizontal=1/(1+ybound*ybound).sqrt()
    scans=[]
    for N in counts:
        smallest=Q(1);largest_z=Q(0);regular=True
        for X,T,U in support.grid(co,N):
            n=support.cross(U,T);norm0,norm1=previous.norm_bounds(n)
            if not norm0>0:regular=False;break
            horiz=previous.norm_bounds(n[:2])[0]/norm1
            smallest=min(smallest,support.old.outward(horiz,-1))
            largest_z=max(largest_z,support.old.outward(abs(n[2]).upper()/norm0,1))
        # The other endpoint has Nx,Ny close to its radial circle value.
        # The raw Gauss chart interpolates the two endpoint elevations.
        dn=v*z*z/(2*d)+dw+u
        nh=min(support.old.ar(smallest),angle.sin()-dn,finite_horizontal)
        amp=(s-r)*a.sin()*nh
        value_gap=amp/2-2*dcenter;hess_gap=amp/2-dsecond
        result=dict(cells=N,regular=regular,horizontal_lower=lower(nh),maximum_point_difference=upper(dcenter),
            maximum_angular_second_difference=upper(dsecond),maximum_outside_arc_gap=lower(value_gap),
            negative_second_derivative_margin=lower(hess_gap),left_abs_normal_z_upper=str(largest_z))
        result['certified_at_every_direction_in_the_registered_gauss_interval']=bool(regular and value_gap>0 and hess_gap>0)
        scans.append(result)
        if result['certified_at_every_direction_in_the_registered_gauss_interval']:break
    return scans
