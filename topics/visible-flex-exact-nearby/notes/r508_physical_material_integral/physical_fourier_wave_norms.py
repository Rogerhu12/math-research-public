"""Full physical angular L2 norms of signed Fourier waves on both radial halves."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, ballstack
from moderate_wave_geometry import dz


def physical_square(data, sine):
    # The physical measure in the Mobius angle has moments r^|j|.
    # Parallel prefix evaluation of the geometric lower triangular filter.
    r = Ball(-.43, 2e-16)
    v = Ball(data.c.copy(), np.broadcast_to(data.r, data.c.shape).copy())
    step, power = 1, r
    while step < data.c.shape[-1]:
        block = v.at((..., slice(step, None))) + power*v.at((..., slice(None, -step)))
        v.c[..., step:], v.r[..., step:] = block.c, block.r
        step *= 2
        power = power*power
    end = v.at((..., -1))
    lead = v.at((..., slice(None, -1)))
    toeplitz = (1-r*r)*(lead*lead).sum(axis=-1) + end*end
    coeff = [Ball(1.)]
    for _ in range(1, data.c.shape[-1]):
        coeff.append(coeff[-1]*r)
    first = (data*ballstack(coeff)).sum(axis=-1)
    return (toeplitz + (-1 if sine else 1)*(first*first))*.5


def observe(path, bubble, expected):
    with path.open('rb') as file:
        digest = hashlib.file_digest(file, 'sha256').hexdigest()
    if expected and digest not in expected:
        raise ValueError('cubic wave identity')
    raw = np.memmap(path, dtype='<f8', mode='r').reshape(-1, 1077)
    if raw[0, 0] > raw[-1, 0]:
        raw = raw[::-1]
    if len(raw) != 18114 or np.any(np.diff(raw[:,0]) <= 0):
        raise ValueError('radial coverage')
    quarter = np.load(bubble, mmap_mode='r') if bubble else None
    if quarter is not None and quarter.shape != (18113, 2, 269):
        raise ValueError('quartic shape')
    r0, r1 = 4.671418214845624, 6.230920331077978
    if max(abs(raw[0,0]-r0), abs(raw[-1,0]-r1)) > 3e-15 or min(raw[1,0]-raw[0,0],raw[-1,0]-raw[-2,0])<.99e-7:
        raise ValueError('outer polynomial support')
    mid = 5.45176731631273
    # The true root-alignment clock is the identity near this section.
    windows = [(r0-1e-14, mid+1e-14), (mid-1e-14,r1+1e-14),
               (r1-.015625*1.156251-1e-13, r1-.015625*.062499+1e-13)]
    peak = np.zeros((3, 5))
    for l in range(0, len(raw)-1, 96):
        e = min(l+96, len(raw)-1)
        a = Ball(raw[l:e,1:].reshape(-1,4,269))
        b = Ball(raw[l+1:e+1,1:].reshape(-1,4,269))
        dt = Ball(raw[l+1:e+1,0,None])-Ball(raw[l:e,0,None])
        masks = [(raw[l:e,0] < end) & (raw[l+1:e+1,0] > start) for start,end in windows]
        for column, power in [(0,2),(1,1)]:
            u = a.at((slice(None),column));v = b.at((slice(None),column))
            k = u + dt*a.at((slice(None),column+2))/3
            m = v - dt*b.at((slice(None),column+2))/3
            if quarter is None:
                controls = [u,k,m,v]
            else:
                controls = [u,(u+3*k)/4,(k+m)/2+Ball(quarter[l:e,column])/6,(3*m+v)/4,v]
            field = ballstack(controls)
            for d in range(power+1):
                value = physical_square(field, d%2).mag()
                maxima = np.max(value, axis=0)
                for i, mask in enumerate(masks):
                    if np.any(mask):
                        index = (0 if column==0 else 3)+d
                        upper = Ball(float(np.max(maxima[mask]))+1e-250).sqrt().mag()
                        peak[i,index] = max(peak[i,index],float((Ball(upper)*1.00001).mag()))
                if d<power:field=dz(field,bool(d%2))
    out = {'sha':digest,'clockPanels':len(raw)-1,'half':peak[:2].tolist(),'pulse':peak[2].tolist()}
    if bubble:
        with bubble.open('rb') as file:out['quarticSHA']=hashlib.file_digest(file,'sha256').hexdigest()
    return out


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('wave',type=Path)
    p.add_argument('--bubble',type=Path)
    p.add_argument('--expected',nargs='*',default=[])
    args=p.parse_args()
    print(json.dumps(observe(args.wave,args.bubble,args.expected)),flush=True)
