"""Verify the retained positive spindle disk over the upper physical interval.

The two-core contact inequality here follows from one center of the first
core and a ball containing the second core. All three additional constraints
on every marked foot are verified on closed parameter boxes.
"""
import json
from pathlib import Path
import numpy as np

from r940_enclose_complete_short_spindle_energy_from_true_normal_samples_and_closed_spherical_cells import PI, R, RP, VH, sn, cs
from r940_verify_the_complete_moving_fillet_and_full_spindle_disk_for_two_deforming_rectangular_cores import (
    HIGH, integrated_height,
)

FIRST = HIGH[1]
INITIAL = np.array([-.28,.29,.12,0.,.10])
CHANGE = INITIAL-FIRST
EPS = 2.e-8
HEIGHT_ERROR = .00005


def prices(boxes, radius=R, fixed_cross=False, anisotropy=0.):
    t, u, az, dt, du, daz = boxes.T
    v, dv = VH*u, VH*du
    a = .83+.17*t
    gate = cs(v)*cs(a*az)+.157-.29*sn(v)
    outside = gate < -(1.29*dv+.17*PI*dt+daz+EPS)
    p = FIRST[None,:]+t[:,None]*CHANGE[None,:]
    cx, disk, wx, wy, wz = p.T
    co, si = cs(az),sn(az)
    G = a*sn(v)
    H = np.sqrt(1-G*G)
    B = a*cs(v)
    Z = integrated_height(a,v)
    old_px = (B-.60*H)*co
    old_pz = Z-.60*G
    errp = .51*dt+1.61*dv+1.01*daz+HEIGHT_ERROR+EPS
    q = -.26+.1952*t
    if fixed_cross:
        q = np.minimum(cx-wx-disk+.40,-.231+.17*t)
    slope = .29*t
    top = .57-.225*t
    side_margin = old_px-q-slope*old_pz-(1.29*errp+(.1952+.29*1.03)*dt+EPS)
    top_margin = top-old_pz-(errp+.225*dt+EPS)

    Yx = (B+radius*H)*co
    Yy = (B+radius*H)*si
    Yz = Z+radius*G
    dx = Yx-cx
    rx = np.sign(dx)*np.maximum(0.,abs(dx)-wx)
    ry = np.maximum(0.,Yy-wy)
    rz = np.maximum(0.,Yz-wz)
    factor = np.maximum(0.,1.-disk/np.maximum(np.hypot(rx,rz),1.e-20))
    dist = np.sqrt((factor*rx)**2+ry**2+(factor*rz)**2)
    core_rate = abs(CHANGE[0])+abs(CHANGE[1])+np.linalg.norm(CHANGE[2:])
    outer_margin = dist-radius-RP-((.40+core_rate)*dt+1.21*dv+1.21*daz+HEIGHT_ERROR+2*EPS)
    outer_margin -= abs(radius-R)* (.34*dt+2.0*dv+daz+EPS)
    outer_margin -= 2*radius*(3*anisotropy+anisotropy**2)
    margins = np.column_stack((side_margin,top_margin,outer_margin))
    done = outside | np.all(margins>0.,axis=1)
    return done,np.where(outside[:,None],np.inf,margins)


def main(radius=R, fixed_cross=False, anisotropy=0.):
    counts = [12,12,28]
    t,u,w = np.meshgrid(*[(np.arange(n)+.5)/n for n in counts],indexing='ij')
    boxes = np.column_stack((t.ravel(),u.ravel(),w.ravel()*PI,
                             np.full(t.size,.5/counts[0]),np.full(t.size,.5/counts[1]),
                             np.full(t.size,PI*.5/counts[2])))
    signs = np.array(np.meshgrid([-1,1],[-1,1],[-1,1])).reshape(3,-1).T
    checked,leaves = 0,0
    least = np.full(3,np.inf)
    for depth in range(12):
        remaining = []
        for start in range(0,len(boxes),6000):
            part = boxes[start:start+6000]
            done,margins = prices(part,radius,fixed_cross,anisotropy)
            checked += len(part)
            leaves += int(done.sum())
            if done.any():
                least = np.minimum(least,np.min(margins[done],axis=0))
            if (~done).any():
                remaining.append(part[~done])
        if not remaining:
            row = dict(checked=checked,leaves=leaves,depth=depth,slacks=least.tolist(),
                       first=FIRST.tolist(),initial=INITIAL.tolist())
            print('UPPER_FULL_SPINDLE_RETURN',json.dumps(row),flush=True)
            Path('upper-full-spindle-return.json').write_text(json.dumps(row,indent=2))
            return row
        parents = np.concatenate(remaining)
        if len(parents)>1500000:
            raise RuntimeError(('parameter refinement limit',depth,len(parents),parents[0]))
        widths = parents[:,3:]*.5
        children = parents[:,:3,None]+widths[:,:,None]*signs.T[None,:,:]
        boxes = np.concatenate((children,np.broadcast_to(widths[:,:,None],children.shape)),axis=1)
        boxes = boxes.transpose(0,2,1).reshape(-1,6)
    raise RuntimeError(('unresolved boxes',len(boxes),boxes[0]))


if __name__ == '__main__':
    main()
