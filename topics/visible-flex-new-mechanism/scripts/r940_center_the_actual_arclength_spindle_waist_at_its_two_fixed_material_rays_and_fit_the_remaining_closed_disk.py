"""Use the actual closed spindle latitude for the squared-radius starting field.

The moving origin fixes the two hard material rays at their initial directions.
The evaluation includes both complete complementary hemispheres and both poles.
"""
import argparse
import numpy as np
from numpy.polynomial.legendre import leggauss
import r940_fit_the_weighted_scalar_determinant_on_a_free_initial_radial_sphere_and_the_complete_spindle_disk as rms
import r940_free_actual_spindle_return_positions_in_both_latitudes_and_on_the_complete_polar_cap as cart
import r940_solve_the_entire_squared_radius_on_a_free_initial_spindle_sphere_by_its_true_local_jet_differential as solver

PI=np.pi
SMARK=np.arccos(-.157)
SFRONT=SMARK+.035
BEND=.208
_original_basis=cart.basis


def smooth(x):
    x=np.clip(x,0.,1.)
    return x**3*(10.+x*(-15.+6*x))


def raw(v,s,t,hard):
    v,s=np.broadcast_arrays(v,s)
    a=(1.-.34*t)[:,None,None]
    shift=a*np.sin(SMARK-SMARK/a)/np.sin(SMARK)
    V=abs(v)
    edge=hard+.035
    cap=1.405
    b=a+(1.-a)*smooth((V-edge)/(cap-edge))
    n,w=leggauss(20)
    Z=np.zeros(np.broadcast_shapes(b.shape,v.shape))
    for lo,hi in [(0,edge),(edge,cap)]:
        d=np.clip(V-lo,0.,hi-lo)
        u=lo+d[...,None]*(n+1)/2
        par=a[...,None]+(1-a[...,None])*smooth((u-edge)/(cap-edge))
        Z+=d*(np.sqrt(np.maximum(0,1-(par*np.sin(u))**2))@w)/2
    Z+=np.where(V>cap,np.sin(V)-np.sin(cap),0.)
    ang=np.arccos(np.clip(np.cos(s),-1.,1.))
    theta=SFRONT/b
    q0=PI-theta
    rad=BEND/np.maximum(.515,np.cos(np.minimum(V,hard)))
    scalar=(PI-SFRONT+rad*q0)/((b+rad)*np.sin(q0))
    low=q0.copy();high=np.zeros_like(q0)+PI/2
    for _ in range(34):
        mid=(low+high)/2
        ok=mid/np.sin(mid)<scalar
        low=np.where(ok,mid,low)
        high=np.where(ok,high,mid)
    q=(low+high)/2
    tag=(scalar>=PI/2)
    q=np.where(tag,PI/2,q)
    ell=np.maximum(0.,PI-SFRONT+rad*q0-(b+rad)*np.sin(q0)*PI/2)
    back=(b+rad)*np.sin(q0)/np.sin(q)-rad
    d=np.maximum(ang-SFRONT,0.)
    rev=rad*(q-q0)
    gamma=theta-np.minimum(d,rev)/rad
    xx=(b+rad)*np.cos(theta)-rad*np.cos(gamma)-np.clip(d-rev,0.,ell)
    yy=(b+rad)*np.sin(theta)-rad*np.sin(gamma)
    xc=(b+rad)*np.cos(theta)+(rad+back)*np.cos(q)-ell
    up=PI-q+(d-rev-ell)/back
    xx=np.where(d>rev+ell,xc+back*np.cos(up),xx)
    yy=np.where(d>rev+ell,back*np.sin(up),yy)
    xx=np.where(ang<=SFRONT,b*np.cos(ang/b),xx)
    yy=np.where(ang<=SFRONT,b*np.sin(ang/b),yy)
    # At an actual circular cap, use the exact circle instead of recovering
    # it by differences of equal transition lengths.
    xx=np.where(b>=1-2.e-14,np.cos(s),xx)
    yy=np.where(b>=1-2.e-14,np.sin(s),yy)
    c=np.cos(v)
    return .5*((c*xx-shift)**2+(c*yy)**2+Z**2)


def seed(v,s,t,hard):
    # Smooth the value and its jets across moving joins. Within the true
    # hard part and around the poles the unaveraged analytic chart is exact.
    q0=raw(v,s,t,hard)
    q=np.zeros_like(q0)
    for dv,ds,w in [(0,0,.36),(.008,0,.12),(-.008,0,.12),
                    (0,.009,.12),(0,-.009,.12),
                    (.010,.011,.04),(-.010,-.011,.04),
                    (.010,-.011,.04),(-.010,.011,.04)]:
        q+=w*raw(v+dv,s+ds,t,hard)
    ang=np.arccos(np.clip(np.cos(s),-1.,1.))
    G=smooth((ang-SMARK-.003)/.018)
    H=smooth((abs(v)-hard-.003)/.018)
    eta=(1.-(1.-G)*(1.-H))*(1.-smooth((abs(v)-1.42)/.04))
    squared=(1.-eta)*q0+eta*q
    # The caller consumes only radii.
    return np.sqrt(2*squared),None


def waist_basis(v,s,m,n):
    b=_original_basis(v,s,m,n)
    # Both u and the common initial radius retain the tabulated closed
    # equatorial shape; their normal second derivatives remain free.
    return b*(np.sin(v)**2/(.09+.91*np.sin(v)**2))[...,None,None]


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['nv','ns','radial','angle','steps','pin']:p.add_argument('--'+k,type=int,required=True)
    p.add_argument('--hard',type=float,required=True)
    a=p.parse_args()
    a.bulge=1.02
    rms.physical_seed=seed
    if a.pin:cart.basis=waist_basis
    solver.main(a)
