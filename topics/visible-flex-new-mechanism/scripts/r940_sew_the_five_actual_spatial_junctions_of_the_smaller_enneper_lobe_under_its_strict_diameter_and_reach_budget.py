"""Read the smaller physical body and construct its five finite C2 common-plane junctions."""
import json
import sys
from pathlib import Path

import numpy as np
from clock import RadialClockGraph, evaluate

def configuration(parent, geometry):
    c = dict(parent)
    for dest, name in [('height','H'),('rho','marked_radius'),('target_reach','r'),('offset_radius','R'),
                       ('raise_start','lift_start'),('raise_width','lift_width'),('raise_amount','lift_amplitude')]:
        c[dest] = float(geometry[name])
    for name in ('hole','top_radius','roll','ramp','cylinder','eccentricity','smoothing'):
        c[name] = geometry[name]
    c['name'] = 'The five surfaces of the smaller Enneper receiver and its raised floor'
    c['diameter_limit'] = float(geometry['diameter_cap'])
    assert c['rho'] == .8352 and geometry['q'] == .8353
    return c

SCALES = np.array([1/8192,1/128,1/128,1/1024,1/8192])

def model(c):
    w = RadialClockGraph(c)
    assert .00145 <= w.c['core_neck'] <= .00155
    return w

def main(parent, small, out):
    c = configuration(json.loads(parent.read_text()), json.loads(small.read_text()))
    out.mkdir(exist_ok=True,parents=True)
    w = model(c)
    (out/'smaller-geometry.json').write_text(json.dumps(c,indent=2))
    original = w.delta.copy()
    rows = []
    for i, scale in enumerate(SCALES,1):
        for test in range(3):
            d = original[i]*scale/(8**test)
            width = .020*w.W[i]
            r = evaluate(w,i,d,width,113,3,out,f'smaller-clock-{i}-{test}-work')
            rows.append(r)
            if r['curvature'] < 2.145:
                held = evaluate(w,i,d,width,241,5,out,f'smaller-clock-{i}-{test}-held')
                rows.append(held)
                if held['curvature'] < 2.145:
                    break
        (out/'smaller-clock-receipts.json').write_text(json.dumps(rows,allow_nan=False))
    print('SMALLER_TRUE_GEOMETRY', w.X.tolist(), w.c['core_neck'], w.cut, flush=True)

if __name__=='__main__':
    main(*map(Path,sys.argv[1:4]))
