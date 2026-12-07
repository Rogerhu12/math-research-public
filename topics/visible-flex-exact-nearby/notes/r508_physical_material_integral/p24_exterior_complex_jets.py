"""Absolute Fourier jets on the full R580 negative material strip."""
import argparse
import hashlib
import json
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
from r508_material_scalar import Ball, Scalar

def upper(f):
    return np.nextafter(float(f), np.inf)

def cw(rad,n):
    with localcontext() as c:
        c.prec=65
        return np.array([upper((Decimal(i)*Decimal(rad)).exp()) for i in range(n)])

def angular_magnitude(a):
    # Physical differentiation times 3(1+a²+2a cos y)/(1-a²).
    n=len(a);b=Ball(.43);v=Ball(a)*Ball(np.arange(n))
    center=3*(1+b*b)/(1-b*b);shift=3*b/(1-b*b)
    out=np.zeros(n+1)
    for off,c in ((0,center),(-1,shift),(1,shift)):
        j=max(0,-off);n0=n-j
        out[j+off:j+off+n0]=(Ball(out[j+off:j+off+n0])+v.at(slice(j,n))*c).mag()
    return out

def run(folder,metric,aligned):
    germs=aligned.read_bytes()
    if hashlib.sha256(germs).hexdigest()!='5d7d6568676470e16719608a7f25b578661e21c4cb50cc1be0e13de1467fe806':raise ValueError('aligned time input')
    for side in json.loads(germs):
        a=side[0];k=a['kap']
        if not (a['t'][0]<=0 and a['t'][1]>=3e-7 and 2<k[0][0] and k[0][1]<21 and all(max(map(abs,row))<limit for row,limit in zip(k[1:],[116,3.3,495]))):raise ValueError('first root germ')
    raw=metric.read_bytes()
    if hashlib.sha256(raw).hexdigest()!='c716a90b7d1a5bfe8fb4e883f64fbc3e1a0935a33c5e4c0bca3fbfb8eb204638':
        raise ValueError('unexpected time cells')
    z=Scalar(folder/'meta.json',folder/'jets.bin')
    rows=json.loads(raw);p=len(z.ca.c)
    maxima=np.zeros((4,p))
    sup=lambda x:float(np.max(x.mag()))
    ca,cb=z.ca.mag(),z.cb.mag()
    # Coefficientwise majorants of both compact correction polynomials and their first derivative.
    bc=(Ball(ca)+Ball(cb)).mag()
    pieces=set(np.flatnonzero((z.times[1:]>=4.671417) & (z.times[:-1]<=6.230921)))
    if not {r['i'] for r in rows}.issubset(pieces):raise ValueError('exterior coverage')
    for i in sorted(pieces):
        v,zp,h,c=z.data(i)
        if not (z.times[i]>=4.65 and z.times[i+1]<=6.25):raise ValueError('exterior clock')
        body=Ball(np.zeros(p));third=Ball(np.zeros(p))
        for j,co in enumerate(c):
            body+=Ball(co.mag())
            if j:third+=Ball(co.mag())*j/h
        # Here x=(t-t_i)/h belongs to [0,1]. The elementary bubble polynomials
        # have coefficient l1 masses <=32 and derivative masses <=224/0.95.
        # On t>=6 both affine continuations satisfy these same bounds.
        vals=[Ball(v.mag())+h*Ball(zp.mag())+h*h*body+Ball(bc)*32,
              Ball(zp.mag())+h*body+Ball(bc)*32,body+Ball(bc)*32,third+Ball(bc)*240]
        for r,val in enumerate(vals): maxima[r]=np.maximum(maxima[r],val.mag())
    w=cw('.080',p+4); tab=[]
    for t in range(4):
        c=maxima[t];row=[]
        for k in range(4-t):
            row.append(float((Ball(c)*Ball(w[:len(c)])).sum().mag()))
            c=angular_magnitude(c)
        tab.append(row)
    return dict(cells=len(rows),pieces=len(pieces),strip=.080,base=tab)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);p.add_argument('clock',type=Path);p.add_argument('aligned',type=Path)
    a=p.parse_args();print(json.dumps(run(a.folder,a.clock,a.aligned),sort_keys=True))
