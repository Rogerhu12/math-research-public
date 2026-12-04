"""Generate directed coefficient and trig intervals for the 2228 curvature checker."""
import argparse
from fractions import Fraction as Q
from pathlib import Path

import mpmath as mp
import numpy as np

from c9e73f4a_mobile_embedding import inputs


def emit(out,values):
    for val in np.array(values,dtype=object).flat:
        x=float(val)
        out.write(f'{np.nextafter(x,-np.inf):.17g} {np.nextafter(x,np.inf):.17g}\n')


def powers(spline,l,r):
    v,w=spline.val(l,0),spline.val(r,0)
    d,e=(r-l)*spline.val(l,1),(r-l)*spline.val(r,1)
    return np.stack([v,d,3*(w-v)-2*d-e,2*(v-w)+d+e])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('warm',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();s,raw,g,edges,_,_=inputs(a.source,a.warm)
    L=Q(s['meridian_scale']);rho=Q(s['flat_radius']);cap=s['cylindrical_cap']
    if cap!={'eta':.017,'ramp':.02975,'curvature':.58,'width':.38,'radial_stop':.08}:
        raise ValueError('unexpected cap')
    edges=sorted(set(edges+[1-Q(cap['width'])/L,1-Q(cap['width'])/(4*L),1-rho/(8*L)]))
    k=s['angular_order'];m=g.tables[0][1].shape[-1]-1;N=64
    with a.output.open('w') as out:
        out.write(f'{len(edges)-1} {k} {m} {N}\n')
        emit(out,[L,rho,cap['eta'],cap['ramp'],cap['curvature'],cap['width'],cap['radial_stop']])
        for l,r in zip(edges[:-1],edges[1:]):
            emit(out,[l,r,r-l])
            out.write(f'{int(r>1-Q(cap["width"])/L)}\n')
            emit(out,powers(raw,l,r));emit(out,powers(g,l,r))
        mp.iv.dps=35
        for j in range(N):
            t=mp.iv.pi*(2*j+1)/(4*N)
            for k0 in range(k+1):
                for v in (mp.iv.cos(k0*t),mp.iv.sin(k0*t)):
                    out.write(f'{np.nextafter(float(v.a),-np.inf):.17g} {np.nextafter(float(v.b),np.inf):.17g}\n')


if __name__=='__main__':
    main()
