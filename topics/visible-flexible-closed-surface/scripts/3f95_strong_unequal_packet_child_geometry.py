"""All-time geometry and held registration of the literal unequal packet position refinements."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import numpy as np

HERE = Path(__file__).resolve().parent

def read(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

G = read('3f95_strong_unequal_packet_child_gram')
B = read('3f95_strong_eight_sharp_child_geometry')
N = G.N

def certify(paths, split, phases):
    ids, fields, _, pairs = G.inputs(paths)
    direct = N.proof()
    n = N.native()
    lo = lambda name: Q(direct['directed'][name][0], N.P.D)
    hi = lambda name: Q(direct['directed'][name][1], N.P.D)
    bounds = {ij: [Q(0)] * 3 for ij in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))}
    for c, m, tx, ty in fields:
        if not (0 < tx[0] < tx[-1] < N.A and max(map(abs,ty)) <= Q('.04')):
            raise ValueError('supports outside the fixed shell joins')
        for x,y in np.argwhere(np.any(c != 0, axis=(2,3))):
            if not (tx[x+3] >= Q('.1109999') or ty[y+9] <= Q('.00465') or ty[y+3] >= Q('.00505')):
                raise ValueError('moving the open holding patch')
        for (a,b),v in bounds.items():
            _,w = B.sharp(c, tx, ty, a, b, split, phases)
            for j in range(3):
                v[j] += Q.from_float(float(w[j]))
    p,v,u = [bounds[k] for k in ((0,0),(1,0),(0,1))]
    c0, eps = sum(p), sum(v)+sum(u)
    s0 = Q('.9995')
    if min(1,(1-n['dx'])**2)-n['dx']*n['dy'] <= s0**2 or s0 <= eps:
        raise ValueError('native and corrected tangent singular value')
    ss = s0-eps
    dn = 2*eps/s0
    xx = n['xxx'] + n['a2']*(n['y1']+n['z1']) + n['a1']**2*(n['y2']+n['z2'])
    xy = n['xxy'] + n['a1']*(n['cy']+n['cz'])
    yy = n['a1']*n['qyy'] + 2*(4*n['b']*n['slope']+n['lam']*n['curl'])
    h0 = max(xx,yy)+xy
    h2 = max(sum(bounds[2,0]),sum(bounds[0,2]))+sum(bounds[1,1])
    k0 = Q('8.934')
    if min(k0-n['kxx'],k0-n['kyy']) <= 0 or (k0-n['kxx'])*(k0-n['kyy']) <= n['kxy']**2:
        raise ValueError('native curvature')
    k = k0*(1+eps/ss)**2 + (dn*h0+h2)/ss**2
    xmin = 1-n['dx']-v[0]
    ymin = n['co']-u[1]
    det = xmin*ymin - (n['dy']+u[0])*(n['a1']*n['y1']+v[1])
    if min(det,xmin,ymin) <= 0:
        raise ValueError('horizontal projection')
    sx = ((n['a1']*n['z1']+v[2])*(n['lam']+u[1])+
          (n['lam']*N.T+u[2])*(n['a1']*n['y1']+v[1]))/det
    sy = (n['lam']*N.T+u[2]+sx*(n['dy']+u[0]))/ymin
    support = (1-sx**2-sy**2)*(Q('.11394034610710')-hi('height')-p[2])-(N.A+p[0])*sx-(Q('.04')+p[1])*sy
    diameter = hi('D')+2*c0
    # The whole top is a graph over the same planar polygon, with identical
    # boundary and unchanged static faces. Compare its two endpoint volumes.
    if max(p) > Q('.001') or N.END+n['a1']*n['U']+p[0] >= N.A: raise ValueError('planar support')
    loss = 2*Q('.86')*Q('.082')*(p[2]+(hi('nx')+hi('ny'))*(p[0]+p[1]))
    reach = N.RAD
    whole_k = max(k,Q('8.951'))
    gates = dict(curvature=1-whole_k*reach,support=support-reach,reach_d=reach-diameter/10,
                 hold=lo('held')-diameter/20,grip=N.GRIP-diameter/5,volume=lo('volume_difference')-loss)
    if min(gates.values())<=0:
        raise ValueError(('whole inequalities', {i:float(w) for i,w in gates.items()}))
    values = dict(K=whole_k, inlay_K=k, support=min(support,Q('.1139403454')), projected_det=det, D=diameter, reach=reach,
                  reach_ratio=reach/diameter,held_ratio=lo('held')/diameter,H_ratio=N.GRIP/diameter,
                  volume_difference=lo('volume_difference')-loss,position_bound=c0,normal_bound=dn)
    return dict(fields=ids,target=G.F,source=N.J.filehash(__file__),all_pass=True,
                units=N.P.D, values={k:float(z) for k,z in values.items()},
                directed={k:[N.I(z).l,N.I(z).h] for k,z in values.items()},
                jet_bounds={str(k):list(map(float,z)) for k,z in bounds.items()},parity_disagreements=pairs)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('fields',type=Path,nargs='+')
    p.add_argument('--split',type=int,default=2)
    p.add_argument('--phase',type=int,default=64)
    o=p.parse_args()
    print(json.dumps(certify(o.fields,o.split,o.phase)),flush=True)
