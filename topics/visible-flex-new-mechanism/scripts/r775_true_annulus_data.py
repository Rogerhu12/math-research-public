"""R775 material area in true ell,sigma, both prescribed surfaces and compensated reference jets."""
from types import FunctionType

import numpy as np

import r750_rigid_annulus as old
import r760_meridian_moments as meridian


weak = old.weak
HC = weak.physical.H
FREE = old.FLAT_START
ANCHOR = old.CLOSE_ELL


def step(t):
    u = np.clip(np.asarray(t, float), 0., 1.)
    active = (t > 0.) & (t < 1.)
    return (u**3*(10.+u*(-15.+6.*u)), 30.*u**2*(1.-u)**2*active,
            60.*u*(1.-u)*(1.-2.*u)*active)


def scaled_step(x, a, b):
    v, d, dd = step((x-a)/(b-a))
    return v, d/(b-a), dd/(b-a)**2


def spatial(x, yz):
    return np.concatenate((np.broadcast_to(x, yz.shape[:-1])[..., None], yz), axis=-1)


def dot(v, w):
    return np.einsum('...i,...i->...', v, w)


def turn90(y):
    return np.stack((-y[..., 1], y[..., 0]), axis=-1)


def compensated(build, phase, ell, s):
    """Capture the original scaled correction before its addition to the large position and tangent."""
    d, ss = np.broadcast_arrays(ell[:, None], s[None, :])
    d, ss = d.ravel(), ss.ravel()
    _, kind, v = build.ring.label(ss)
    orient = np.where(kind == 0, 1., np.where(kind == 2, -1., 0.))
    w = weak.physical.native_w(v)[0]
    calls = [(abs(v) > pulse.lo) & (abs(v) < pulse.hi) & (orient != 0) & (w != 0)
             for pulse in build.pulses(phase)]
    calls = [mask for mask in calls if np.any(mask)]
    gained = np.zeros((6, len(d), 3))
    old_product = weak.fields.product
    index = 0
    def capture(weights, value):
        nonlocal index
        part = old_product(weights, value)
        mask = calls[index]
        if len(part) != 6 or len(part[0]) != np.count_nonzero(mask):
            raise ValueError('unknown native compensated collar correction')
        gained[:, mask, :] += np.asarray(part)
        index += 1
        return part
    fn = weak.fields.collar_jets
    physical = FunctionType(fn.__code__, {**fn.__globals__, 'product': capture},
                            fn.__name__, fn.__defaults__, fn.__closure__)
    original = physical(build, phase, d, ss, True)
    if index != len(calls):
        raise ValueError('incomplete original thin-collar six jets')
    shape = (6, len(ell), len(s), 3)
    return gained.reshape(shape), np.asarray(original).reshape(shape)


def embedding(layer, ring):
    x,cx,sx,curvature,U,Ul,Us,Ull,Uls,Uss,z=(layer[k] for k in
        ('x','cx','sx','curvature','U','Ul','Us','Ull','Uls','Uss','z'))
    gamma, T, N, k, ks = ring
    speed = 1.+k*U
    return np.array([
        spatial(x[:, None], gamma-U[..., None]*N),
        spatial(cx[:, None], -Ul[..., None]*N),
        spatial(z, speed[..., None]*T-Us[..., None]*N),
        spatial((-curvature*sx)[:, None], -Ull[..., None]*N),
        spatial(z, (k*Ul)[..., None]*T-Uls[..., None]*N),
        spatial(z, (ks*U+2*k*Us)[..., None]*T+(k*speed-Uss)[..., None]*N)])


def fixed_layer(build, ell, sigma):
    """This layer depends only on the real source and exact material labels."""
    ell, sigma = np.asarray(ell, float), np.asarray(sigma, float)
    if np.min(ell) < 0. or np.max(ell) > ANCHOR+1.e-13:
        raise ValueError('outside the R750 physical annulus')
    p = build.ring.length
    s = sigma/p
    src = build.ring.jets(s)
    _, kind, v = build.ring.label(s)
    orient = np.where(kind == 0, 1., np.where(kind == 2, -1., 0.))
    wt, ws, wss = weak.physical.native_w(v)
    weight = abs(orient)*wt
    ws, wss = orient*ws, abs(orient)*wss
    sign = np.where(abs(v) < .6, 1., -1.)*np.sign(v)*orient/weak.B0
    rr = build.radius_at(ell)
    x, u = build.profile.read(rr)[:2]
    angle, curvature = meridian.original(build, ell-meridian.START)
    cx, sx = np.cos(angle), np.sin(angle)
    # The true vertical open strip has horizontal cosine identically zero.
    cx = np.where(ell >= FREE, 0., cx)
    psi, pl, pll = weak.physical.physical_psi(ell, build.order)
    U = u[:, None] + psi[:, None]*(weight*sign)
    Ul = sx[:, None] + pl[:, None]*(weight*sign)
    Us = psi[:, None]*(ws*sign)
    Ull = (curvature*cx)[:, None] + pll[:, None]*(weight*sign)
    Uls = pl[:, None]*(ws*sign)
    Uss = psi[:, None]*(wss*sign)
    z = np.zeros((len(ell), 1))
    layer=dict(x=x,cx=cx,sx=sx,curvature=curvature,U=U,Ul=Ul,Us=Us,Ull=Ull,Uls=Uls,Uss=Uss,
               z=z,src=src,ell=ell,sigma=sigma,perimeter=p,
               sleeve_weight=weight,sleeve_weight_s=ws,sleeve_weight_ss=wss)
    source=embedding(layer,src)
    h=np.sqrt(dot(source[2],source[2]))
    a=dot(source[1],source[2])/h
    br=np.sqrt(dot(source[1],source[1])-a*a)
    layer.update(source=source,h=h,a=a,b=br)
    return layer


def native(build, phase, ell, sigma, layer=None):
    """Prescribed surface and true-rim data evaluated on one previously paid fixed layer."""
    if layer is None:
        layer=fixed_layer(build,ell,sigma)
    ell,sigma,src,source,U=(layer[k] for k in ('ell','sigma','src','source','U'))
    s=sigma/layer['perimeter']
    dest=build.target(phase).jets(s) if phase else src
    fixed={k:layer[k] for k in ('source','h','a','b','sleeve_weight','sleeve_weight_s','sleeve_weight_ss',
                                  'ell','sigma','perimeter')}
    if not phase:
        return {**fixed,'ref':source.copy(),'angular_gap':np.zeros_like(layer['h'])}
    outer=embedding(layer,dest)
    qtip = old.turn(phase)
    inner = source @ qtip.T
    inner[0] = old.prescribed(build, phase, source[0])
    w, wl, wll = scaled_step(ell, .052, .598)
    gap = inner-outer
    ref = outer+w[None, :, None, None]*gap
    ref[1] += wl[:, None, None]*gap[0]
    ref[3] += 2.*wl[:, None, None]*gap[1]+wll[:, None, None]*gap[0]
    ref[4] += wl[:, None, None]*gap[2]
    dt = outer[2, ..., 1:]-inner[2, ..., 1:]
    square = ((1-w)[:, None]*(src[3]-dest[3])*U*(2.+(src[3]+dest[3])*U)
              +(w*(1.-w))[:, None]*dot(dt, dt))
    if phase:
        collar = ell <= 2.*HC
        if np.any(collar):
            tiny, literal = compensated(build, phase, ell[collar], s)
            b = tiny[2, ..., 1:]
            square[collar] -= 2.*dot(ref[2, collar, :, 1:], b)+dot(b, b)
            ref[:, collar] = literal
    if np.min(layer['h']) <= 0. or np.min(dot(ref[2, ..., 1:], ref[2, ..., 1:])) <= .01:
        raise ArithmeticError('projected angular reference chart unavailable')
    return {**fixed,'ref':ref,'angular_gap':square}

