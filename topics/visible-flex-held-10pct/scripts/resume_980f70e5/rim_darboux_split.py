"""Split the two finite signed rim traces by R14's Darboux equation, with rational whole-circle bounds."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import sys

import numpy as np

GEOMETRY = Path(__file__).resolve().parents[1] / 'resume_a1252693' / 'geometry'
sys.path.insert(0, str(GEOMETRY))
from affine_macro_model import metric_key, specification
from radial977_joint_design import FIELD, PHYS, SH
from run_angular_refinement import digest, read, write


def rational(x):
    return Fraction(float(x))


def plus(x, y, sign=1):
    n = max(len(x), len(y))
    return [(x[i] if i < len(x) else 0) + sign*(y[i] if i < len(y) else 0) for i in range(n)]


def times(x, k):
    return [k*v for v in x]


def product(x, y, sines=False):
    """cos(iu)cos(ju) or sin(iu)sin(ju), with u=2 theta and physical d/dtheta factors below."""
    out = [Fraction(0)]*(len(x)+len(y)-1)
    for i, v in enumerate(x):
        for j, w in enumerate(y):
            value = v*w/2
            out[abs(i-j)] += value
            out[i+j] += -value if sines else value
    return out


def derivative(x):
    return [-2*i*v for i,v in enumerate(x)]  # signed sine coefficients


def at(x, v):
    prev, curr = Fraction(1), v
    result = x[0]
    for value in x[1:]:
        result += value*curr
        prev,curr=curr,2*v*curr-prev
    return result


def up(x):
    return math.nextafter(float(x), math.inf)


def down(x):
    return math.nextafter(float(x), -math.inf)


def bounds(numerator, denominator, points):
    # The common denominator stays positive by its cosine Wiener bound.
    c = denominator[0] - sum(map(abs,denominator[1:]))
    if c <= 0:
        raise ValueError('The absolute cosine coefficients do not prove positive denominator')
    sample = max(abs(at(numerator,x))/at(denominator,x) for x in points)
    return dict(lower=down(sample),upper=up(sum(map(abs,numerator))/c)), sample


def split(height, w, radius, slopes, seconds):
    """Quantities attached to the finite archived physical traces, including both means."""
    E=1+w*w
    full_height=[0]+height
    Ht=derivative(full_height)
    Htt=[-4*j*j*v for j,v in enumerate(full_height)]
    quantities=[]
    for correction, second in zip(slopes, seconds, strict=True):
        p=plus(correction,[w])
        c=plus(Htt,times(p,radius/E))
        b=plus(derivative(p),times(Ht,1/radius),-1)
        defect=plus(product(c,second),product(b,b,sines=True),-1)
        quantities.append((p,b,c,second,defect))
    p0,b0,c0,a0,e0=quantities[0]
    p1,b1,c1,a1,e1=quantities[1]
    for c in (c0,c1):
        if c[0] <= sum(map(abs,c[1:])):
            raise ValueError('The input includes a nonpositive or unproved Darboux branch')
    dp=plus(p1,p0,-1)
    da=plus(a1,a0,-1)
    prop=plus(product(plus(b0,b1),derivative(dp),sines=True),times(product(a0,dp),radius/E),-1)
    indep=plus(e1,e0,-1)
    assert plus(prop,indep)==product(c1,da)
    pts=[Fraction(i,64) for i in range(-64,65)]
    output = {}
    for label, numerator, denominator in (
        ('slope_gap',dp,[1]),('mixed_gap',derivative(dp),[1]),
        ('second_gap',da,[1]),('propagated_second',prop,c1),
        ('independent_second',indep,c1),('annulus_residual_over_shoulder_C',e0,c1),
        ('shoulder_residual_over_shoulder_C',e1,c1)):
        if label=='mixed_gap':
            # Square the sine polynomial before evaluation in the cosine coordinate.
            span,_=bounds(product(numerator,numerator,sines=True),[1],pts)
            output[label]=dict(lower=math.nextafter(math.sqrt(max(0.,span['lower'])),-math.inf),
                               upper=up(sum(map(abs,numerator))))
        else:
            output[label],_=bounds(numerator,denominator,pts)
    output['min_positive_C_lower']=[down(c[0]-sum(map(abs,c[1:]))) for c in (c0,c1)]
    output['independent_fraction_of_second_upper']=up(Fraction(output['independent_second']['upper']) /
                                                     Fraction(output['second_gap']['lower']))
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('field','shoulder','out'):
        parser.add_argument('--'+key,required=True,type=Path)
    args=parser.parse_args()
    sh=read(args.shoulder/'summary.json')
    history=read(args.field.parent/'history.json')
    fid=digest(args.field)
    row=next(v for v in history if v.get('accepted') and v['field_sha256']==fid)
    gf=args.field.parent/row['geometry']; g=read(gf)
    assert digest(gf)==row['geometry_file_sha256']
    assert sh['solver_success'] and sh['fixed'] and digest(args.shoulder/'state.npz')==sh['raw_sha256']
    assert digest(args.shoulder/'physical.npz')==sh['quintic_sha256']
    if fid==FIELD:
        assert sh['raw_sha256']==SH and sh['quintic_sha256']==PHYS
    else:
        assert sh['specification_sha256']==fid
    with np.load(args.field) as z:
        H=z['Hphysical']
        assert z['geometry'].item()==metric_key(g)==row['metric']==sh['annular_metric']
        assert g==specification(g['log_bernstein'],z['coefficients'])
        assert len(H)==row['modes']==32 and np.array_equal(H,sh['imposed_height'])
        assert [float(v).hex() for v in H]==row['target_height_hex']
        radius,w=rational(z['R'].item()),rational(z['W'].item())
        # Every supported physical ramp vanishes on a neighborhood of R.
        assert max(Fraction(win[2]) for win in g['macro_affine']['windows'])<radius
        pairs=[(z['slope'],sh['physical_slope']), (z['second'],sh['physical_second'])]
        slopes,seconds=[[[rational(x) for x in side] for side in pair] for pair in pairs]
        assert all(len(v)==len(H)+1 for v in slopes+seconds)
        result=split(list(map(rational,H)),w,radius,slopes,seconds)
    record=dict(field=fid,geometry_file=digest(gf),metric=row['metric'],raw_shoulder=sh['raw_sha256'],
                physical_shoulder=sh['quintic_sha256'],shoulder_summary=digest(args.shoulder/'summary.json'),
                finite_jet_source='stored signed slope/second Fourier coefficients including both means',
                comparison='shoulder minus annulus; cos(2 j theta); physical radius increases toward interface',
                exact_polynomial_identity=True,dyadic_cosine_test_points=129,**result)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    write(args.out,record)
    print(json.dumps(record,allow_nan=False))


if __name__=='__main__':
    main()
