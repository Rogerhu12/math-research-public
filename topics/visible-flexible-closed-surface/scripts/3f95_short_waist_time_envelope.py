"""Enclose the spatial jets for every time of the literal clamped thick-waist tensor."""
import hashlib,math
from fractions import Fraction as Q
import numpy as np


def apply(T,co,parent,phase_path):
    raw=np.load(phase_path);f=np.load(parent)
    x=raw['x'];ks=np.asarray(raw['time_modes'])
    parent_id=co.sha
    if str(raw['parent'])!=parent_id or x.dtype!=np.float64 or x.shape!=(2*len(ks),*f['c'].shape) or not np.isfinite(x).all():
        raise ValueError('different spacetime position or true initial surface')
    if not np.array_equal(ks,3*np.arange(1,len(ks)+1)) or len(ks)==0:raise ValueError('wrong physical phase coordinates')
    # For every h in [0, pi/3], (cos(kh)-1,sin(kh)) belongs to these exact intervals.
    weights=[T.I(-2.,0.) if j%2==0 else T.I(-1.,1.) for j in range(len(x))]
    tensors=np.pad(x.reshape(len(x),co.n+co.mult-2,1+2*len(co.ks),3),((0,0),(3,3),(0,0),(0,0)))
    nodes=[Q(i,5) for i in range(6)]
    inverse=T.inv_q([[math.comb(5,i)*v**i*(1-v)**(5-i) for i in range(6)] for v in nodes])
    for j in range(co.n):
        W=T.six_weights(j,inverse,co.n,co.mult);l=j+(co.mult-1 if 2*j>=co.n else 0)
        base,oldD=co.bez[j]
        # Differentiate each actual time coefficient before applying its uniform time hull.
        total=[q for q in base];third=oldD[-1]
        for tensor,w in zip(tensors,weights):
            controls=T.stack([sum(T.rat(c)*T.I(y) for c,y in zip(row,tensor[l:l+6],strict=True)) for row in W])
            d1=(controls[1:]-controls[:-1])*(5*co.n);d2=(d1[1:]-d1[:-1])*(4*co.n);d3=(d2[1:]-d2[:-1])*(3*co.n)
            total=[p+w*q for p,q in zip(total,[controls,d1,d2])]
            third=third+w*T.floorv(d3)
        co.bez[j]=(total,[T.floorv(total[1]),T.floorv(total[2]),third])
    xid=hashlib.sha256(x.tobytes()).hexdigest()
    co.sha=hashlib.sha256(('thick-waist-full-I0-v1\n'+parent_id+'\n'+xid+'\n'+str(ks.tolist())).encode()).hexdigest()
    return dict(parent=parent_id,temporal_coefficients=xid,temporal_modes=ks.tolist(),
                archive=hashlib.sha256(phase_path.read_bytes()).hexdigest(),phase='h in [0,pi/3], cos(kh)-1 and sin(kh)')
