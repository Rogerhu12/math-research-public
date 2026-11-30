"""Check the reach bound for all normals, including the annular boundary cones."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path

def check(row):
    r0=Q('1.02');radius=Q('.405');speed=Q('.106');hess=Q('.777')
    a,b,c,d,e=map(lambda y:Q(float(y)),row['arrays_upper'])
    assert a*a+(b/r0)**2<speed**2
    assert max(c+d/r0**2,(d+e)/r0**2)<hess
    pi_upper=Q(22,7)
    global_factor=1-pi_upper*speed/2
    cutoff=radius/(r0*global_factor)
    ell=Q('1.05')
    assert ell-ell**3*cutoff**2/6>1
    local_factor=1-speed*ell
    hessian_bound=(1+speed)/r0+hess*ell**2
    assert local_factor**2>radius*hessian_bound
    return dict(field=row['field'],reach_lower=str(radius),angle_cutoff_upper=str(cutoff),
                global_chord_lower=str(global_factor),short_chord_lower=str(local_factor),
                reach_comparison_margin=str(local_factor**2-radius*hessian_bound))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+')
    for f in p.parse_args().files:
        for line in f.read_text().splitlines():print(json.dumps(check(json.loads(line))))
