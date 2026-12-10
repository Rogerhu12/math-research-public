"""Verify graph-only thickness obstruction from binary64 geometric hard inputs."""
from fractions import Fraction as Q
import json

def check(h):
    ri,_,_,H,b,rc,_,d,*_=map(lambda x:Q(float(x)),h['o'])
    t=Q(int(1000*(rc+b)/5),1000)
    # D0 >= 2w and w=rc+b(1+.05 pi/2)>rc+b pointwise.
    inner=True if (abs(d)+t)**2+ri**2<rc**2 else False
    margins=[(rc+b)/5-t,2*t-(rc-ri),H-2*t-Q(27,25)*b,
             rc*rc-(abs(d)+t)**2-ri**2]
    return dict(t=str(t),strict=[v>0 for v in margins],
                lowerMillionths=[int((v*10**6).__floor__()) for v in margins],
                passes=inner and all(v>0 for v in margins))
if __name__=='__main__':
    rows=json.load(open('tilt_scalar.json'))['result']['best']
    print(json.dumps([check(r) for r in rows]))
