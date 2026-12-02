"""A necessary three-dimensional chord-length test for every shoulder-only repair at a registered cap."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import numpy as np

from cartesian_axis_collar import shoulder_node


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def lo(x):return math.nextafter(float(x),-math.inf)
def hi(x):return math.nextafter(float(x),math.inf)


def square_min(a,b):
    return Q(0) if a<=0<=b else min(a*a,b*b)


def sqrt_upper(x):
    h=hi(math.sqrt(float(x)))
    while Q(h)**2<x:h=hi(h)
    return Q(h)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('axis','tensor','physical','out'):ap.add_argument('--'+n,type=Path,required=True)
    a=ap.parse_args();axis=read(a.axis);phys=read(a.physical)
    assert axis['tensor']==sha(a.tensor) and axis['physical_metric']==sha(a.physical) and phys['physical_metric_transfer_paid']
    deriv=max(Q(abs(float(v))) for v in phys['profile']['coordinate_derivative_interval'])
    eps=Q(1,10**6)
    with np.load(a.tensor) as z:
        knots=list(map(Q,z['knots']));jets=z['jets'];odd=z['odd'];even=z['even'];lift=Q(z['lift_width'].item())
        assert 0<lift<knots[-1] and np.array_equal(even,2*np.arange(1,len(even)+1))
    rows=[]
    for j,row in enumerate(axis['symmetry_axes']):
        xlo,xhi=map(Q,row['cap_horizontal_coordinate'])
        zend=shoulder_node(jets,odd,even,j,-1)[1][0]
        zlo,zhi=[zend+Q(x) for x in row['delta_height_mean_aligned']]
        failed=[];sample=[];first_clear=None;worst_width=None
        for count in range(1,len(knots)):
            k=len(knots)-1-count
            if knots[k]<=lift:break
            end=knots[-1];width=end-knots[k]
            (x,_,_),(z0,_,_)=shoulder_node(jets,odd,even,j,k)
            # The reflection rays have zero angular warp and warp derivative in s.
            # In the original stored material chart the true target radial speed is |h'(s)|.
            allowed=(1+eps)*(deriv*width)**2
            xx=square_min(xlo-x,xhi-x);zz=square_min(zlo-z0,zhi-z0);d2=xx+zz
            if d2>allowed:
                margin=(d2-allowed)/(sqrt_upper(d2)+sqrt_upper(allowed))
                failed.append(count)
            else:margin=Q(0)
            if first_clear is None and not margin:first_clear=count
            dzbounds=None
            if xx<=allowed:
                room=sqrt_upper(allowed-xx)
                dzbounds=[lo(z0-zhi-room),hi(z0-zlo+room)]
            item=dict(count=count,anchor_index=k,width=lo(width),width_exact=str(width),
                squared_chord_lower=lo(d2),squared_length_upper=hi(allowed),chord_excess_lower=lo(margin) if margin else 0.,
                possible_extra_vertical_translation=dzbounds)
            if count in (1,32,96,128,160,196):sample.append(item)
            if margin:worst_width=item
        rows.append(dict(angle=row['angle'],excluded_anchors=len(failed),
                         widest_excluded_anchor=worst_width if failed else None,
                         first_unexcluded_anchor=first_clear,samples=sample))
    ret=dict(axes=sha(a.axis),tensor=sha(a.tensor),physical=sha(a.physical),source=sha(Path(__file__)),
             physical_metric_tolerance=str(eps),radial_coordinate_speed_upper=hi(deriv),
             axis_results=rows,scope='At each excluded anchor the Euclidean endpoint distance exceeds the maximum target-metric material arc length. Every repair in the common mean-height placement that preserves that shoulder point and the cap endpoint must therefore fail. Extra vertical translations are screened separately; passing a chord test is only necessary.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(ret,indent=2,allow_nan=False)+'\n')
    for row in rows:print(row['angle'],row['widest_excluded_anchor'],row['first_unexcluded_anchor'])
if __name__=='__main__':main()
