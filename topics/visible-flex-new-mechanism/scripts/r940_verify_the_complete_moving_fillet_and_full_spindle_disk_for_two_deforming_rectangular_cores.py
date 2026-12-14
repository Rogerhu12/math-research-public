"""Cover each full moving convex contact and the whole prescribed spindle disk.

Parameter t is physical throughout [.66,.83].  The printed minimum clearances
are conservative lower bounds over accepted closed boxes. Both mirrors are
used. No energy or first-form conclusion follows from the geometric cover.
"""
import json
import os
from pathlib import Path

import numpy as np

from r940_enclose_complete_short_spindle_energy_from_true_normal_samples_and_closed_spherical_cells import (
    PI, R, RP, VC, VH, sn, cs,
)

L2 = R + RP
EPS = 2.e-8
Z_ERR = 3.5e-5
LOW = np.array([-.42653418,.58156254,.10000000,0.,.32000000])
HIGH = [
    np.array([-.30182243,.29402582,.37323139,.10093632,.08897410]),
    np.array([-.17097910,.32454166,.13724855,.08396036,.09668917]),
]


def integrated_height(a, v):
    # |(sqrt(1-a^2 sin(v)^2))''| <= 3 on this full interval.
    # The 64-panel midpoint error is < 3.5e-5.
    total = np.zeros_like(v)
    for j in range(64):
        total += np.sqrt(1-(a*sn(v*((j+.5)/64)))**2)
    return v*(total/64)


def contact_threshold(a, radius=R):
    L2 = radius+RP
    g = a*sn(VC)
    d = a*cs(VC)/np.sqrt(1-g*g)
    length = d+radius
    target = 2*radius
    return (target**2-np.sqrt((length**2-target**2)*(L2**2-target**2)))/length


def prices(boxes, cap, high, radius_value=R, anisotropy=0.):
    L2=radius_value+RP
    t, u, az, dt, du, daz = boxes.T
    a = .66+.17*t
    parameters = LOW[None,:]+t[:,None]*(high-LOW)[None,:]
    cx, disk, wx, wy, wz = parameters.T
    if cap:
        g = a*sn(VC)
        h = np.sqrt(1-g*g)
        d = a*cs(VC)/h
        tip = integrated_height(a, np.full_like(t,VC)) - d*g
        wxz, wz0 = (1-u)*h, (1-u)*g+u
        scale = np.hypot(wxz,wz0)
        H, G = wxz/scale, wz0/scale
        radius, height = (d+radius_value)*H, tip+(d+radius_value)*G
        epos = 1.10*dt+1.64*du+1.04*daz+Z_ERR+EPS
        enorm = .32*dt+2.*du+daz+EPS
    else:
        v = VC*u
        G = a*sn(v)
        H = np.sqrt(1-G*G)
        radius = a*cs(v)+radius_value*H
        height = integrated_height(a,v)+radius_value*G
        epos = .4*dt+1.25*VC*du+1.04*daz+Z_ERR+EPS
        enorm = .22*dt+1.20*VC*du+daz+EPS

    epos += abs(radius_value-R)*enorm
    ca,sa = cs(az),sn(az)
    dx = radius*ca-cx
    rx = np.sign(dx)*np.maximum(0.,np.abs(dx)-wx)
    ry = np.maximum(0.,radius*sa-wy)
    rz = np.maximum(0.,height-wz)
    factor = np.maximum(0.,1.-disk/np.maximum(np.hypot(rx,rz),1.e-20))
    rx *= factor
    rz *= factor
    length = np.sqrt(rx*rx+ry*ry+rz*rz)
    slope = abs(high[0]-LOW[0])+abs(high[1]-LOW[1])+np.linalg.norm(high[2:]-LOW[2:])
    eresid = epos + slope*dt + EPS
    # The nearest-point residual is one-Lipschitz in the sample point.
    # Its variation with the core is at most its center, widths and radius changes.
    shift=2*radius_value*(3*anisotropy+anisotropy**2)
    no_contact = np.abs(length-L2)>eresid+shift+EPS
    normal_dot = (H*ca)*rx+(H*sa)*ry+G*rz
    floor = contact_threshold(.66+.17*(t-dt),radius_value)-EPS
    if anisotropy:
        amin=.66+.17*(t-dt)
        dmin=amin*cs(VC)/np.sqrt(1-(amin*sn(VC))**2)
        first=dmin/(1+anisotropy)**2+radius_value
        second=RP/(1+anisotropy)**2+radius_value
        target=2*radius_value
        cos_floor=(target**2-np.sqrt((first**2-target**2)*(second**2-target**2)))/(first*second)
        floor=L2*(cos_floor+4*anisotropy)+shift
    margin = normal_dot - (L2+shift)*enorm - eresid - floor - 2*EPS
    contact_done = no_contact | (margin>0.)

    if cap:
        hard_done = np.ones(len(t),bool)
        hard_floor = np.full_like(t,np.inf)
    else:
        v = VC*u
        # The hard disk satisfies cos(v)cos(a*az)+.157-.29 sin(v) >= 0.
        # a*az <= .83*pi < pi everywhere, so cosine is monotone on that range.
        test = cs(v)*cs(a*az)+.157-.29*sn(v)
        outside_hard = ((v-VC*du>VH+EPS)
                        | (test < -(1.29*VC*du+.17*PI*dt+.83*daz+EPS)))
        hard_floor = length-L2-eresid-shift-EPS
        hard_done = outside_hard | (hard_floor>0.)
        hard_floor = np.where(outside_hard,np.inf,hard_floor)
    done = contact_done & hard_done
    return done, np.where(no_contact,np.inf,margin), hard_floor


def certify(cap, high, radius_value=R, anisotropy=0.):
    counts = [12,12,28]
    meshes = [(np.arange(n)+.5)/n for n in counts]
    t,u,w = np.meshgrid(*meshes,indexing='ij')
    boxes = np.column_stack((t.ravel(),u.ravel(),PI*w.ravel(),
                             np.full(t.size,.5/counts[0]),np.full(t.size,.5/counts[1]),
                             np.full(t.size,PI*.5/counts[2])))
    signs = np.array(np.meshgrid([-1,1],[-1,1],[-1,1])).reshape(3,-1).T
    checked, leaves = 0,0
    lower = np.array([np.inf,np.inf])
    for level in range(12):
        remaining = []
        for start in range(0,len(boxes),6000):
            part = boxes[start:start+6000]
            done, contact, hard = prices(part, cap, high, radius_value, anisotropy)
            checked += len(part)
            leaves += int(done.sum())
            if done.any():
                lower = np.minimum(lower, [contact[done].min(),hard[done].min()])
            if (~done).any():
                remaining.append(part[~done])
        if not remaining:
            return dict(checked=checked,leaves=leaves,depth=level,
                        contact_dot_slack=float(lower[0]),
                        hard_distance_slack=None if cap else float(lower[1]))
        parents = np.concatenate(remaining)
        if len(parents)>1100000:
            raise RuntimeError(('insufficient current partition',cap,level,len(parents),parents[0]))
        widths = parents[:,3:]*.5
        children = parents[:,:3,None]+widths[:,:,None]*signs.T[None,:,:]
        boxes = np.concatenate((children,np.broadcast_to(widths[:,:,None],children.shape)),axis=1)
        boxes = boxes.transpose(0,2,1).reshape(-1,6)
    raise RuntimeError(('unresolved closed boxes',cap,len(boxes),boxes[0]))


if __name__ == '__main__':
    k = int(os.environ.get('CORE_PAIR','0'))
    # Positive inner balls: each flat-core x interval contains zero throughout,
    # since d+wx-|cx| is concave on this linear path and positive at its ends.
    for p in [LOW,HIGH[k]]:
        assert p[1]+p[2]-abs(p[0]) > .24
    data = dict(pair=k,core0=LOW.tolist(),core1=HIGH[k].tolist(),
                latitude=certify(False,HIGH[k]),cap=certify(True,HIGH[k]))
    print('UNIFORM_REBUILT_CORE_CERTIFICATE',json.dumps(data),flush=True)
    Path('uniform-rebuilt-core.json').write_text(json.dumps(data,indent=2))
