"""Upper bounds for any contraction equal to its plateau on the specified radial tail."""
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

data=Path('radius.json').read_bytes()
assert hashlib.sha256(data).hexdigest()=='3117bfb4db533dd25827985f1ea1007b5e7cedff0ce9505ad2141127c57b5528'
rows=json.loads(data)
assert sorted((j,k) for j,k,*_ in rows)==[(j,k) for j in range(240) for k in range(102)]
bounds=[Fraction(0)]*102
for j,k,mode,printed in rows:
    assert mode in (0,1,2) and math.isfinite(printed) and 0<=printed<2
    # The original interval upper endpoint was serialized by a binary64 conversion.
    # Use a rational larger than its maximum rounding error for values in this range.
    u=Fraction.from_float(printed)+Fraction(1,10**12)
    if mode==1:
        u=min(u,Fraction(149308,100000))+Fraction(14,100000)
    else:
        u=min(u,Fraction(1493223,1000000))
    bounds[k]=max(bounds[k],u)
out={}
for k in (16,32,40,46,49,54,60,62,66,69,72,74,76,78,79,83,86,89,94,98):
    a=max(bounds[:k]);b=max(bounds[k:])
    for alpha in (3,10,28,45):
        hi=2*max(a,(1-Fraction(alpha,10**6))*b)
        # Report an upward-rounded bound at eleven decimal places.
        z=math.ceil(hi*10**11)/10**11
        out[str((k,alpha))]=z
    print('RADIAL_TAIL',k,'inside',float(a),'outside',float(b),'D',*[out[str((k,n))] for n in (3,10,28,45)],flush=True)
Path('radius-after-a-material-contraction.json').write_text(json.dumps(out,sort_keys=True))
