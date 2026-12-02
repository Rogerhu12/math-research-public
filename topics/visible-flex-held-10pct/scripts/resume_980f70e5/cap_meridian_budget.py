"""Certify a target-metric meridian length for the q151 affine cap, including the rotational core."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1]
if (SCRIPTS / 'resume_a1252693/geometry').is_dir():
    sys.path.insert(0, str(SCRIPTS / 'resume_a1252693/geometry'))
from affine_macro_polynomials import atoms, background, decode
from annulus_lobatto import R, W, fl


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate(field, geometry, certificate, epsilon):
    F = Fraction
    with np.load(field) as data:
        cells, controls = decode(json.loads(geometry.read_text()), data)
        metric = data['geometry'].item()
    template = json.loads(certificate.read_text())
    assert digest(certificate) == 'e98632f7e8f5936ec09019210cb866ce930d1caa240328ab786b565cb33fe4dd'
    assert template['config_sha256'] == '8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'
    radius, outer, tolerance = F(R), F(1,10**5), F(epsilon)
    assert 0 <= tolerance < 1 and 0 < outer < radius and F(cells[-1][1]) > 0
    assert all(abs(F(c)) < 3 for _, _, cc in cells for c in cc)
    # On the inner scaled template ri < outer, h = ri/R and |w| <= 1.1*h*sup |w0|.
    # The frozen log metric outside that cap satisfies |w| = r*|a| <= 3*outer.
    micro_w = max(F(float(1.1))*outer/radius*F(str(template['all_cells_slope_upper'])),3*outer)
    integral = outer*micro_w**2
    pieces = list(atoms(outer,radius))
    for lo,hi in pieces:
        w,_ = background(lo,hi,fl.K,radius,controls)
        square = w*w
        integral += (hi-lo)*sum(F(v[0],(j+1)*square.den) for j,v in enumerate(square.a))
    # sqrt(1+t) <= 1+t/2 for t>=0, first on the true target's radial speed and then on the metric error.
    target_length = radius + integral/2
    induced_length = (1+tolerance/2)*target_length
    upward = lambda v: math.nextafter(float(v), math.inf)
    return dict(field=digest(field),geometry=digest(geometry),metric=metric,
                template_certificate=digest(certificate),macro_atoms=len(pieces),
                target_radius_exact=str(radius),micro_radius_exact=str(outer),micro_abs_w_upper=upward(micro_w),
                integral_w_squared_upper=upward(integral),target_meridian_length_upper=upward(target_length),
                relative_metric_error_assumed=epsilon,induced_length_upper_if_metric_bound=upward(induced_length),
                induced_length_upper_exact=str(induced_length),
                scope='The target meridian bound is unconditional for this fixed metric. The bound on the induced distance to the rim assumes the stated whole-cap metric error or the same one-sided radial speed bound.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','certificate','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--epsilon',required=True)
    args=parser.parse_args()
    record=calculate(args.field,args.geometry,args.certificate,args.epsilon)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in record.items() if k != 'induced_length_upper_exact'}))


if __name__=='__main__':
    main()
