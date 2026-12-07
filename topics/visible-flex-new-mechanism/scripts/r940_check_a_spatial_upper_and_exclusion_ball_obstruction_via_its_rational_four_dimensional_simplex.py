"""Certify the absence of an ordinary XYZ point using five exact upper/exclusion spheres.

Pass the registered JSON containing 'spheres' and lattice unit 'Q'. Each sphere row begins
with its sign (+1 upper, -1 exclusion), three center coordinates and its radius.
"""
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]))


def verify(rows, scale):
    if len(rows) != 5:
        raise ValueError("five registered spheres required")
    # The physical lift is (x_1,x_2,x_3,z), with z=|x|^2.
    a = [[-2*v for v in row[1:4]]+[1] for row in rows]
    b = [row[4]**2-sum(v*v for v in row[1:4]) for row in rows]
    sign = [row[0] for row in rows]
    if any(e not in (-1,1) for e in sign):
        raise ValueError("invalid sense")
    determinants = [determinant(a[:i]+a[i+1:]) for i in range(5)]
    weights = [sign[i]*(-1)**i*determinants[i] for i in range(5)]
    if weights[0] < 0:
        weights = [-v for v in weights]
    if min(weights) <= 0:
        raise ValueError("the five signed rows do not positively span four-space")
    common = gcd(*weights)
    weights = [v//common for v in weights]
    assert all(sum(w*s*r[j] for w,s,r in zip(weights,sign,a))==0 for j in range(4))
    rhs = sum(w*s*v for w,s,v in zip(weights,sign,b))
    if rhs < 0:
        return dict(positive_weights=weights,farkas_residual=rhs)
    gaps=[]
    for i in range(5):
        mat=a[:i]+a[i+1:];right=b[:i]+b[i+1:];den=determinants[i]
        point=[Fraction(determinant([r[:k]+[v]+r[k+1:] for r,v in zip(mat,right)]),den)
               for k in range(4)]
        assert all(s*(sum(u*v for u,v in zip(row,point))-bb)<=0 for row,bb,s in zip(a,b,sign))
        gaps.append((point[3]-sum(x*x for x in point[:3]))/scale**2)
    if min(gaps)<=0:
        raise ValueError("the concave minimum fails to exclude an ordinary point")
    return dict(positive_weights=weights,minimum_physical_gap=str(min(gaps)),
                physical_gaps=[str(v) for v in gaps],rounded_down_to_nine_places=[(v.numerator*10**9)//v.denominator for v in gaps])


if __name__=="__main__":
    for arg in sys.argv[1:]:
        data=json.loads(Path(arg).read_text())
        print(json.dumps(verify(data["spheres"],data["Q"])))
