"""Uniform true-ray signs for the complete same-direction optical weak blocks."""
from fractions import Fraction as F
from pathlib import Path
import json

from matched_optical_weak_moments import bounds, up, down, root


def run():
    r0,r1=1/F('1.358273'),1/F('.820988')
    w0,w1=1/F('1.112'),F('1.726')
    W0,W1=F('.627'),F('4.426')
    C0,C1=F('.385'),F('7.61')
    denom0,denom1=w0*W0*C0*r0,w1*W1*C1*r1
    E=up(3*w1*w1*F('.00061')/W0)
    metrics=json.loads(Path('metric.json').read_text())
    q=json.loads(Path('clipped-curvature.json').read_text())
    if (q['totalEta'],q['totalXi'])!=('1.000014e-7','.00010022'):
        raise ValueError('wrong joint metric enclosure')
    L,R=F(4.671418214845624)+F('.00014'),F(6.230920331077978)-F('.00014')
    lo=hi=pos=bad=F(0); count=0;cursor=L
    def add(width, k0,k1):
        nonlocal lo,hi,bad,pos
        n0,n1=-2*k1-E,-2*k0+E
        lo+=down(n0*width/denom0)
        hi+=up((min(F(0),n1)/denom1+max(F(0),n1)/denom0)*width)
        pos+=up(max(F(0),n1)*width/denom0)
        if n1>0: bad+=width
    for row in q['rows']:
        m=metrics[row['index']]
        l,r=max(F(m['l']),L),min(F(m['r']),R)
        if l>=r:continue
        if l!=cursor: raise ValueError('middle gap')
        cursor=r
        a,b=map(F,map(float,row['minusK']))
        add(r-l,a,b);count+=1
    if cursor!=R:raise ValueError('missing northern terminal')
    width=F('.000140001')
    for mu in (F('20.54'),F('2.27355')):add(width,F(0),mu*width)
    # The positive/negative whole-width charges also enclose the uncertain
    # lengths of the end collars. No directional or reflected ray is excluded.
    if hi>=0:raise ValueError('lost signed weak coercivity')
    return {'middleBoxes':count,'minusSameLegMultiplier':bounds([-hi,-lo]),
            'possiblePositivePotentialTimeUpper':bounds([F(0),bad])[1],
            'positivePotentialIntegralUpper':bounds([F(0),pos])[1]}

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))
