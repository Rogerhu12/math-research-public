"""Real physical derivative majorants on every material polynomial piece."""
import numpy as np
from math import factorial
from r508_material_scalar import Scalar,Ball
from pathlib import Path
import sys
def powers(z):
    acc=np.zeros((5,5))
    widths=np.arange(z.jets.shape[1])
    ang=np.ones((5,len(widths)))
    for a in range(1,5):ang[a]=ang[a-1]*8*(widths+a-1)
    for i in np.flatnonzero((z.times[1:]>4.66)&(z.times[:-1]<6.24)):
        v,p,h,co=z.data(i)
        # Bubble coefficients of the exact central pieces are bounded on all of [4.66,6.24].
        b=10000*(z.ca.mag()+z.cb.mag());B=[c.mag() for c in co]
        lo=float(h.c-h.r)*.99999999
        rows=[v.mag()+h.mag()*p.mag()+(h.mag()**2)*sum(B)+b,
              p.mag()+h.mag()*sum(B)+b,sum(B)+b,
              sum(k*c for k,c in enumerate(B))/lo+b,
              sum(k*(k-1)*c for k,c in enumerate(B))/(lo*lo)+b]
        for t in range(5):
            for a in range(5-t):
                acc[t,a]=max(acc[t,a],np.sum(rows[t]*ang[a])*(1+1e-10)+1e-13)
    return acc
if __name__=='__main__':
    p=Path(sys.argv[1]);z=Scalar(p/'meta.json',p/'jets.bin')
    print(powers(z))
