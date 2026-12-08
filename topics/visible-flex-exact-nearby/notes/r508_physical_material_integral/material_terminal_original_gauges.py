"""Read the two affine gauges of the explicit meridian at its unchanged nodes."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import sys
import numpy as np

def main(root):
    def file(name):
        p,=root.rglob(name)
        return p
    def load(name,sha):
        p=file(name)
        if sha256(p.read_bytes()).hexdigest()!=sha:
            raise ValueError(name)
        return np.load(p,mmap_mode="r",allow_pickle=False)
    nodes=load('nodes.npy','83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff')
    y=load('values.npy','b7d6d3af015ef008e48d65becfa9345b5457a081b191d17c6e02e9feff89af6d')
    if y.shape!=(4120,355,3) or nodes[2032]!=5.244888502563817: raise ValueError('wrong gauge node')
    # The three slices are IEEE binary64. Fraction(float(value)) reads each exactly.
    f=file('field355-prices-0.npz')
    with np.load(f,allow_pickle=False) as t:
        if t['cut'].shape!=(2,47,5) or t['anchor'].shape!=(47,5):raise ValueError('wrong quintics')
        c=t['cut'][:,0].copy()
        a=t['anchor'].copy()
    s=F(float(2.171e-7));r=F(43,100)
    weights=[(1-r*r)*j*r**(j-1) if j else F(0) for j in range(355)]
    centers=[]; fx=lambda x:F(float(x))
    for z,b in enumerate(((1,-s,1,0,0),(1,0,F(-1,2),2,F(-1,2)),(1,s,0,0,1))):
        mean=F(150339791332564632726461,2**128)+sum(w*(fx(S)-fx(N)) for w,S,N in zip(b,c[0],c[1]))
        anchor=F(29756493648893159442542,2**128)+sum(weights[j]*sum(w*fx(v) for w,v in zip(b,a[j])) for j in range(47))
        centers.append((mean-fx(y[0,0,z])+fx(y[-1,0,z]),anchor-sum(w*fx(v) for w,v in zip(weights,y[2032,:,z]))))
    # Original R497 Q128 reference allowances; all later additions are rational.
    mean=max(abs(z[0]) for z in centers)+F('1e-30')
    anchor=max(abs(z[1]) for z in centers)+F('2.24e-20')
    assert mean**2+anchor**2 < F('2.3e-20')**2
    print('EXPLICIT_ORIGINAL_GAUGES',json.dumps(dict(center=[[float(x) for x in z] for z in centers],absolute=[float(mean),float(anchor)],joint='2.3e-20',quintic=sha256(f.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]))
