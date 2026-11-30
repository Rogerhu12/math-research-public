"""One actual initial polynomial and the area-preserving strong-reference deformations."""
from functools import lru_cache
import numpy as np
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import (
    L, W, R, START, BREAKS, SIGMA, S, constant, compose, hinge, rule, theta, velocity)
from r938_true_spatial_directions_on_the_complete_rounded_strip import smooth, square

INNER=.370
OUTER=.385
INTEGRAL=2*INNER+(OUTER-INNER)

def axial_weight(x):
    y=np.clip((abs(x)-INNER)/(OUTER-INNER),0.,1.)
    b=1-S(y)
    derivative=-30*y*y*(1-y)**2*np.sign(x)/(OUTER-INNER)
    return b,derivative

def axial_displacement(material):
    u=material[:,:,0]
    x=u[:,0]
    nodes,weights=rule()
    points=np.unique(np.r_[BREAKS,-OUTER,-INNER,INNER,OUTER])
    P,P1,_=velocity(START)
    primitive=np.zeros(len(x),dtype=complex)
    for lo,hi in zip(points[:-1],points[1:]):
        widths=np.clip(x-lo,0.,hi-lo)
        sel=np.flatnonzero(widths>0.)
        if len(sel):
            y=lo+widths[sel,None]*(nodes+1.)/2.
            v=P(theta(y)[0]/np.pi)*axial_weight(y)[0]
            primitive[sel]+=widths[sel]*(v@weights)/2.
    angle,k,_=theta(x)
    v=P(angle/np.pi)
    dv=P1(angle/np.pi)*k/np.pi
    b,bd=axial_weight(x)
    return compose(u,primitive,b*v,bd*v+b*dv)

@lru_cache(maxsize=1)
def perimeter():
    # One curved quadrant comprises one narrow actual polynomial shoulder and one exact circular arc.
    nodes,weights=rule();z=SIGMA*(nodes+1.)/2.
    p,d,_=hinge(z)
    shoulder=(SIGMA/2.)*(weights@np.sqrt(1.+d*d/(4*(R*R-p))))
    rad=np.sqrt(R*R-SIGMA*SIGMA/28.)
    return 4*(shoulder+rad*np.arccos(SIGMA/(2*rad)))

def dimensions(t):
    contraction=.9*float(S(t))
    length=L-contraction*INTEGRAL
    P=perimeter()
    width=(P*(L-length)+2*W*(P+2*L))/(2*(P+2*length))
    return contraction,length,width

def changed_width(material):
    y=material[:,:,1]
    return 2*smooth((y+constant(W))/(2*W))-constant(np.ones(len(y)))

def finite_base(reference,axial,lateral,t):
    if t==0.:return reference
    contraction,length,width=dimensions(t)
    Y=reference.copy()
    Y[:,:,0]-=contraction*axial.real
    Y[:,:,2]-=contraction*axial.imag
    Y[:,:,1]+=(width-W)*lateral
    return Y

def free_columns(material):
    from r938_shear_the_complete_strong_turn_and_measure_signed_curvature_area import centers
    from r938_true_spatial_directions_on_the_complete_rounded_strip import expjet
    u,y,h=np.moveaxis(material,-1,0)
    # These columns move all four original tip vertices. The broad lateral column can undo the entire extra width.
    wide=changed_width(material);one=constant(np.ones(len(u)))
    raw=[one,wide,u/(L/2+R),y/(W+R),h/R]
    for x in (-.30,0.,.30):
        for z in (-.084,.084):
            w=expjet(-.5*(square((u-constant(x))/.22)+square((h-constant(z))/.082)))
            raw.extend((w,prodjet(w,wide),prodjet(w,y/(W+R))))
    for x,y0,z,sx,sy,sz in centers():
        z0=-.5*(square((u-constant(x))/sx)+square((y-constant(y0))/sy)+square((h-constant(z))/sz))
        raw.append(expjet(z0))
    return np.stack(raw,axis=2)

from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import prod as prodjet
