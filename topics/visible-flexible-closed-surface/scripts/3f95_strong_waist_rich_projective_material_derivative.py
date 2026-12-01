"""Exact derivative bounds for an angle-dependent radial material chart on both outer sheets."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def parsed(inp):
    with np.load(inp,allow_pickle=False) as z:
        c=z['coefficients'];n=int(z['spans']);ks=z['modes'].tolist();lo=float(z['vlo']);hi=float(z['vhi'])
        if not (0<lo<hi<1) or c.shape!=(2,n-1,len(ks)) or len(set(ks))!=len(ks) or not np.isfinite(c).all():
            raise ValueError('invalid material field')
        results=[]
        for j,(left,right) in enumerate(((1-hi,1-lo),(lo,hi))):
            t=[Q(float(x)) for x in np.r_[[left]*5,np.linspace(left,right,n+1),[right]*5]]
            controls=np.pad(c[j],((3,3),(0,0)))
            maxima=[Q(0)]*len(ks);angle=Q(0);position=Q(0)
            for k,frequency in enumerate(ks):
                v=[Q(float(a)) for a in controls[:,k]]
                maxima[k]=max(abs(5*(v[i+1]-v[i])/(t[i+6]-t[i+1])) for i in range(len(v)-1))
                cap=max(map(abs,v))
                position+=cap;angle+=abs(frequency)*cap
            total=sum(maxima)
            if total>=1:raise ValueError(('monotonicity not certified',total))
            results.append(dict(chart=0 if not j else 5,exact_derivative_perturbation=str(total),
                exact_angular_derivative_bound=str(angle),exact_displacement_bound=str(position),
                lower_jacobian=str(1-total),lower_jacobian_display=float(1-total)))
        return dict(archive_sha=hashlib.sha256(Path(inp).read_bytes()).hexdigest(),
            coefficient=hashlib.sha256(c.tobytes()).hexdigest(),source=str(z['source']),parent=str(z['parent']),
            supports=[[float(1-hi).hex(),float(1-lo).hex()],[lo.hex(),hi.hex()]],results=results)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('field')
    args=parser.parse_args();print(json.dumps(parsed(args.field)))
