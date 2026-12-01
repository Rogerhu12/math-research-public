"""Exact angular derivatives of the R152 polynomial at theta=pi/4, r=5e-6."""
from fractions import Fraction as Q
import json, sys
from pathlib import Path
import mpmath as mp

q20=Path(__file__).resolve().parents[2]/'resume_605683e0/q20'
sys.path.insert(0,str(q20))
from regular_tensor_cap import polynomials
from phase_mesh import digest, SHA, METRIC, RADIUS, SLOPE

def iv(value):
    return mp.iv.mpf(value.numerator)/value.denominator

files=list(map(Path,sys.argv[1:4]))
assert tuple(map(digest,files))==SHA
polys,_=polynomials(*files,radius=RADIUS,slope=SLOPE,metric_sha=METRIC)
r=Q(1,200000)
rad=r/Q.from_float(RADIUS)
xx,yy,zz=Q(0),Q(0),Q(0)
for (axis,m),row in polys.items():
    if m==0 or not row:
        continue
    val=Q(0)
    for a in reversed(row):
        val=rad*val+a
    if axis==0:
        assert m%2==1
        xx-=m*val*({1:1,3:1,5:-1,7:-1}[m%8])
    elif axis==1:
        assert m%2==1
        yy+=m*val*({1:1,3:-1,5:-1,7:1}[m%8])
    else:
        assert m%2==0
        zz-=m*val*({0:0,2:1,4:0,6:-1}[m%8])
# Actual vectors: X_theta=(xx/sqrt(2), yy/sqrt(2), zz),
# P_theta=(-r/sqrt(2), r/sqrt(2), 0).
native=((xx*xx+yy*yy)/2+zz*zz)/(r*r)-1
gap=(((xx+r)**2+(yy-r)**2)/2+zz*zz)/(r*r)
mp.iv.dps=55
v=mp.iv.log(iv(r/Q(1,10**9)))/mp.iv.log(mp.iv.mpf(10000))
chi=v**3*(10+v*(-15+6*v))
loss=chi*(1-chi)*iv(gap)
zloss=chi*(1-chi)*iv((zz/r)**2)
flat=chi*iv(native)-loss
for k,x in [('chi',chi),('ztheta/r',iv(zz/r)),('native_angular_error',iv(native)),
            ('normalized_tangent_gap_squared',iv(gap)),('interpolation_loss',loss),
            ('height_only_loss',zloss),('actual_flattened_angular_error',flat)]:
    print(k,mp.iv.nstr(x,16))

