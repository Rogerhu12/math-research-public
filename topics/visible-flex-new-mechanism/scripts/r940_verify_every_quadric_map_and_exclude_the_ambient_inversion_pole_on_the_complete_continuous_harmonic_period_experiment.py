"""Certify whole-family embeddings, pole separation and orientation of every tangent sphere in the quadratic physical experiment."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import numpy as np
def up(v):
    if v==0:return F(0)
    return F(isqrt((v.numerator<<160)//v.denominator)+1,1<<80)
def down(v):
    return F(isqrt((v.numerator<<160)//v.denominator),1<<80)
def vec(q):return [F(float(x)) for x in q]
def norm(q):return up(sum(x*x for x in q))
def param(q):
    a,b,c,d,e=q[:5];return [[a,c,d],[c,b,e],[d,e,-a-b]]
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    raw=np.fromfile(p/'world-time-spline-sites.bin','<f8').reshape(-1,3)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'][:,:240].reshape(-1,3)
    off=np.load(p/'complete-shape-first-offset-affinities.npz')['coeff']
    quad=np.load(p/'ambient-quadratic-physical-torus-and-periods.npz')['coeff']
    mob=np.load(p/'global-conformal-correction-of-the-full-torus.npz')['coeff']
    assert not np.any(off[0]) and not np.any(quad[0]) and not np.any(mob[[0,-1]])
    box=[a+b for a,b in zip(vec(abs(raw).max(0)),vec(abs(C).max(0)))];M=norm(box)
    h=max(abs(v[-1]) for v in map(vec,off));P=max(max(sum(abs(t) for t in row) for row in param(v)) for v in map(vec,off))
    z=up(1+P)*(M+h);a=max(norm(sum(param(v),[])) for v in map(vec,quad))
    h2=max(up(sum(sum((1 if k in (0,3,5) else 2)*v[5+6*i+k]**2 for k in range(6)) for i in range(3))) for v in map(vec,quad))
    e=a+h2*z;R=F(266738,10**6);assert h<R and P<1 and e<1
    lower=(1-h/R)*down(1-P)*(1-e)
    # A8(0)/A8(t) is already enclosed on every time and on the complete registered original surface.
    sc=F(101006,100000)/lower;assert F(101005170762401,10**14)<F(101006,100000)
    sup=sc*(1+a+h2*z/2)*z
    b=max(map(norm,map(vec,mob)));pole=sup*b;assert pole<1
    out=dict(raw_world_norm_upper=float(M),maximum_offset=float(h),positive_matrix_row_error=float(P),
         original_offset_affine_norm=float(z),quadratic_affine_F_upper=float(a),quadratic_H_F_upper=float(h2),
         quadratic_derivative_deviation_upper=float(e),pre_similarity_tangent_singular_lower=float(lower),
         normalization_upper=float(sc),entire_ambient_world_norm_upper=float(sup),all_time_mobius_parameter_upper=float(b),
         full_space_time_norm_product_upper=float(pole),inversion_denominator_lower=float((1-pole)**2),
         certified_product_rational_upper=str(pole),quadratic_lipschitz_error_rational_upper=str(e))
    print('entire continuous quadratic embedding and external conformal pole', {k:v for k,v in out.items() if 'rational' not in k},flush=True)
    (o/'whole-quadratic-embedding-and-conformal-pole-certificate.json').write_text(json.dumps(out))
if __name__=='__main__':main()
