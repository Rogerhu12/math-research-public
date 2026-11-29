"""Actual R750 rings, two prescribed physical boundaries and movable transverse centres.

There is no new radial material coordinate. The height wave is half-periodic
in original arclength. The optional centre translation applies to the entire
ring in one fixed world direction, also on the opposite angular half.
"""
import math

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

import r775_periodic_material_controls as controls
import r775_true_annulus_data as material


START = .050069
END = .602
BUMP_START = .056
BUMP_LENGTH = .540
KERNEL_RADIUS = .002
ACCELERATION = 11.
PITCH = .15
OUTER = (.052, .095)
PITCH_UP = (.056, .235)
PITCH_DOWN = (.404, .598)


def angle_mesh(build, degree, refinement):
    """Every original shoulder and both endpoints occur before the new subdivisions."""
    _, old = controls.actual_cuts(build, degree)
    half = build.ring.length/2.
    mid = 2.+build.ring.LU/2.
    cuts = np.unique(np.r_[old, mid, half])
    labels=controls.split_grid(cuts, .024/refinement, None)
    for exact in (0.,mid,half):
        labels[abs(labels-exact)<32*np.finfo(float).eps*max(1.,exact)]=exact
    return np.unique(labels)


def radial_mesh(build, degree, refinement):
    original, _ = controls.actual_cuts(build, degree)
    shifts = BUMP_START+BUMP_LENGTH*np.array([0.,.25,.75,1.])
    ends = np.r_[START, END, OUTER, PITCH_UP, PITCH_DOWN,
                 shifts-KERNEL_RADIUS, shifts+KERNEL_RADIUS]
    full = np.unique(np.r_[original[(original>START) & (original<END)], ends])
    labels=controls.split_grid(full, .014/refinement, None)
    for exact in (START,END):
        labels[abs(labels-exact)<32*np.finfo(float).eps]=exact
    return np.unique(labels)


def smooth_integral_power(x, power):
    """Integral of (x-y)_+^power/power! against 15(1-(y/e)^2)^2/(16e)."""
    x = np.asarray(x, float)
    e = KERNEL_RADIUS
    u = np.clip(x/e,-1.,1.)
    out = np.zeros_like(x)
    for i in range(power+1):
        moment = np.zeros_like(x)
        for j, weight in ((0,1.), (2,-2.), (4,1.)):
            exponent = i+j+1
            moment += weight*(u**exponent-(-1.)**exponent)/exponent
        out += math.comb(power,i)*x**(power-i)*(-e)**i*moment
    return 15.*out/(16.*math.factorial(power))


def centre_motion(ell, phase):
    ell = np.asarray(ell, float)
    if not 0.<=phase<=1.:
        raise ValueError('R802 material phase outside [0,1]')
    delta = np.array([np.zeros_like(ell) for _ in range(3)])
    shifts = BUMP_START+BUMP_LENGTH*np.array([0.,.25,.75,1.])
    for index, power in enumerate((2,1,0)):
        for at, weight in zip(shifts,(1.,-2.,2.,-1.),strict=True):
            delta[index] += weight*smooth_integral_power(ell-at,power)
    live = (ell>shifts[0]-KERNEL_RADIUS) & (ell<shifts[-1]+KERNEL_RADIUS)
    return ACCELERATION*np.sqrt(phase)*np.where(live[None,:],delta,0.)


def pitch_values(ell, phase):
    left = material.scaled_step(ell,*PITCH_UP)[0]
    right = 1.-material.scaled_step(ell,*PITCH_DOWN)[0]
    return PITCH*np.sqrt(phase)*left*right


def reference(build, phase, ell, sigma):
    """Call the original physical ring at its real material labels, including wrap."""
    layer = material.fixed_layer(build,np.array([ell]),sigma)
    true = material.native(build,phase,np.array([ell]),sigma,layer)
    return true['ref'][0,0].copy(),true['ref'][2,0].copy(),layer


def pitched(P,tangent,build,sigma,slope):
    P=P.copy();tangent=tangent.copy()
    half = build.ring.length/2.
    rate = 2.*np.pi/half
    at = 2.+build.ring.LU/2.
    phi = rate*(sigma-at)
    P[:,0] += slope*np.sin(phi)/rate
    tangent[:,0] += slope*np.cos(phi)
    return P,tangent


def inverse_degree_one(x, primitive, total, knots, masses):
    """Invert a strictly increasing finite cumulative function with its true winding."""
    half=knots[-1]
    winding=np.floor(x/total).astype(np.int64)
    local=x-winding*total
    ids=np.clip(np.searchsorted(masses,local,side='right')-1,0,len(knots)-2)
    out=np.empty_like(x)
    for i,(goal,cell) in enumerate(zip(local,ids,strict=True)):
        a,b=knots[cell:cell+2]
        if goal<=masses[cell]:
            root=a
        elif goal>=masses[cell+1]:
            root=b
        else:
            root=brentq(lambda z:float(primitive(z))-goal,a,b,xtol=5.e-15)
        out[i]=root+winding[i]*half
    return out


def sample_registered(build,phase,ell,sigma):
    """Original body plus three actual full-ring differences at one radial slice.

    The first two differences are the unpitched and the even pitched normalized
    displacements. The third is the odd pitched axial part. For either pitch
    sign the speed, inverse material label and rescaling are identical because
    the reference axial tangent vanishes on this whole live interval.
    """
    half=build.ring.length/2.;anchor=2.+build.ring.LU/2.
    sigma=np.asarray(sigma,float)
    if (sigma.ndim!=1 or sigma[0]!=0. or sigma[-1]!=half or np.any(np.diff(sigma)<=0.)
            or np.count_nonzero(sigma==anchor)!=1):
        raise ValueError('R802 requires distinct half-ring labels including both ends and the physical U centre')
    if not START<=ell<=END:
        raise ValueError('R802 correction belongs to the long material S')
    P0,V0,layer=reference(build,phase,ell,sigma)
    if np.max(abs(V0[:,0]))>1.e-13:
        raise ValueError('the frozen reference angular x derivative changed')
    i=int(np.flatnonzero(sigma==anchor)[0])
    theta=np.unwrap(np.arctan2(layer['src'][1][:,1],layer['src'][1][:,0]))
    if abs(theta[-1]-theta[0]+np.pi)>1.e-9:
        raise ValueError('incorrect winding of source angular tangent on the true half')
    rr=build.radius_at(np.array([ell]))
    _,offset,*_=build.profile.read(rr)
    u=float(offset[0])
    material_mass=sigma+u*(theta-theta[0])
    H=half-np.pi*u
    if abs(material_mass[-1]-H)>2.e-12 or np.min(np.diff(material_mass))<=0.:
        raise ValueError('original source arclength labels are not strictly increasing')
    gamma=float(material.scaled_step(np.array([ell]),*OUTER)[0][0])
    slope=float(pitch_values(np.array([ell]),phase)[0])
    delta=[];diagnostics=[]
    # Both sine waves vanish exactly at the two anchored material centres.
    # The first is already in the original array; the other is its exact
    # material half-turn, independently known from the prescribed reference.
    opposite=reference(build,phase,ell,np.array([anchor+half]))[0][0]
    centre=.5*(P0[i]+opposite)
    for t in ((0.,slope) if slope!=0. else (0.,)):
        Q,V=pitched(P0,V0,build,sigma,t)
        speed=np.linalg.norm(V,axis=1)
        # The piecewise-cubic speed is monotone on each original data interval.
        if np.min(speed)<=0. or not np.isfinite(speed).all():
            raise ValueError('collapsed trial ring')
        estimate=PchipInterpolator(sigma,speed).antiderivative()
        mass=estimate(sigma);L=float(mass[-1])
        if abs(mass[0])>1.e-14 or L<=0. or np.min(np.diff(mass))<=0.:
            raise ValueError('nonmonotone registered trial mass')
        goals=mass[i]+(material_mass-material_mass[i])*(L/H)
        y=inverse_degree_one(goals,estimate,L,sigma,mass)
        # Receive Q at the actual shifted labels, not from a polyline of sampled Q.
        labels=np.mod(y,2*half)
        if np.array_equal(labels,sigma):R=Q
        else:
            shifted=reference(build,phase,ell,labels)
            R=pitched(shifted[0],shifted[1],build,labels,t)[0]
        actual=centre+(H/L)*(R-centre)
        correction=gamma*(actual-P0)
        diagnostics.append(dict(trial_slope=t,estimated_half_length=L,exact_source_half_length=H,
                    source_speed_lower=float(layer['h'].min()),trial_speed_lower=float(speed.min()),
                    anchor_error=float(y[i]-anchor),first_to_last_winding_error=float(y[-1]-y[0]-half),
                    inverse_labels=y,auxiliary_sample_speed=speed,old_material_mass=material_mass))
        delta.append(correction)
    ordinary=delta[0];slanted=delta[-1]
    even=slanted.copy();even[:,0]=0.
    odd=np.zeros_like(even);odd[:,0]=slanted[:,0]
    # True boundary rows are used as literal zero constraints for the later C2 polynomial.
    if ell in (START,END) or phase==0.:
        ordinary[:]=0.;even[:]=0.;odd[:]=0.
    return dict(positions=np.stack((ordinary,even,odd)),sigma=sigma,ell=float(ell),
                zero_phase=(phase==0.),duplicate_zero_pitch_reused=(slope==0.),registrations=diagnostics)
