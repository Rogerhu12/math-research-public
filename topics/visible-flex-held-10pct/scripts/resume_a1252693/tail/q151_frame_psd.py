"""Tighten a paid R161 horizontal-frame remainder using its exact zero radial entry."""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def q_upper(v):
    y=float(v)
    if F(y)<v:y=math.nextafter(y,math.inf)
    assert F(y)>=v
    return y


def main():
    a=argparse.ArgumentParser(description=__doc__)
    for n in ('cartan','curvature','out'):a.add_argument('--'+n,type=Path,required=True)
    o=a.parse_args()
    c=json.loads(o.cartan.read_bytes());k=json.loads(o.curvature.read_bytes())
    assert sha(o.cartan)==k['cartan_sha256']
    assert c['field_sha256']==k['field_sha256'] and c['geometry_sha256']==k['geometry_sha256']
    assert c['physical_radius_height_jets_sha256']==k['physical_radius_height_jets_sha256']
    W=F(c['max_abs_background_slope']);Eroot=1+W**2/2
    eps=F(c['relative_metric_upper']);assert 0<=eps<1
    chi=F(k['chi_over_r']);v=F(k['V_over_r2']);vt=F(k['dtheta_V_over_r2'])
    B=Eroot*chi+v;D=chi+vt;assert min(B,D)>=0
    # For every real unit direction the vector-valued covariant-2jet difference
    # has norm <= 2B |u1 u2| + D u2^2, since its rr entry is exactly zero.
    # Test lambda I-[[0,B],[B,D]] by its two principal minors.
    scale=1<<128;disc=D**2+4*B**2
    sq=math.isqrt((disc.numerator*scale**2)//disc.denominator)
    if sq**2*disc.denominator<disc.numerator*scale**2:sq+=1
    lam=(D+F(sq,scale))/2
    assert lam>=D and lam*(lam-D)>=B**2
    form=max(map(F,k['micro_and_regular_formal_shape']));result=(form+lam)/(1-eps)
    packet=dict(field=c['field_sha256'],metric=c['geometry_sha256'],cartan_sha256=sha(o.cartan),
                curvature_sha256=sha(o.curvature),radius_height_jets=c['physical_radius_height_jets_sha256'],
                maximum_relative_metric=q_upper(eps),B_mixed=q_upper(B),D_angular=q_upper(D),
                psd_lambda_upper=q_upper(lam),psd_exact_margin=str(lam*(lam-D)-B**2),
                principal_exact_upper=str(result),principal_upper=q_upper(result),below_3_35=result<F('3.35'),
                scope='Actual original R160 circular horizontal frame and its finite scalar annulus. A reattached frame needs its own B,D and incoming discrepancy.')
    o.out.write_text(json.dumps(packet,indent=2)+'\n');print(json.dumps(packet),flush=True)


if __name__=='__main__':main()
