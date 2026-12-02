"""Bounds for the two actual finite pieces in the same mean-height Cartesian registration."""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import numpy as np


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def hi(q):return math.nextafter(float(q),math.inf)
def lo(q):return math.nextafter(float(q),-math.inf)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('cap','tensor','registration','shoulder-geometry','shoulder-diameter','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    a=ap.parse_args();cap=read(a.cap);reg=read(a.registration);g=read(a.shoulder_geometry);d=read(a.shoulder_diameter)
    assert reg['cap']==sha(a.cap) and reg['tensor']==sha(a.tensor)==g['data_sha256']==d['tensor_sha256']
    assert g['failed_boxes']==0 and g['boxes']>0 and reg['metric']==cap['metric']==d['source_metric']
    with np.load(a.tensor) as z:mean=F(z['jets'][0,2*len(z['odd']),-1])
    Z=F(cap['polar_absolute_height_upper']);rho=F(cap['polar_horizontal_radius_upper'])
    ns=F(cap['upward_unit_normal_lower']);loss=F(cap['support_affine_origin_below_pole']['subtracted_constant_upper'])
    lower,upper=mean-Z,mean+Z
    assert lower>Z and 0<ns<=1
    support=lower*ns-loss
    # The published shoulder diameter proof bounds twice the maximum origin norm,
    # including its true central lift. Its origin is the tensor's own origin.
    sh_radius=F(d['shoulder_diameter_upper'])/2
    rho_squared=rho*rho+(upper+Z)**2
    assert rho_squared<=sh_radius**2
    gap=F(d['analytic_core_axis_gap_exact']);diam=2*sh_radius
    result=dict(cap=sha(a.cap),registration=sha(a.registration),tensor=sha(a.tensor),
                shoulder_geometry=sha(a.shoulder_geometry),shoulder_diameter=sha(a.shoulder_diameter),source=sha(Path(__file__)),
                shoulder_rim_mean_exact=str(mean),aligned_cap_pole_height=[lo(lower),hi(upper)],
                aligned_cap_support_lower=lo(support),aligned_origin_radius_upper=hi(sh_radius),
                aligned_union_diameter_upper=hi(diam),analytic_core_axis_gap_over_union_diameter_lower=lo(gap/diam),
                scope='The actual two material pieces before a seam repair, in their common rigid registration. The curve gap, derivatives, embedding of a repaired collar and its reach require separate checks.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
