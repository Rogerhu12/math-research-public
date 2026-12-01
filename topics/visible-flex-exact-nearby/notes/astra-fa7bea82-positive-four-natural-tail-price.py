"""Strict residual prices for the same four actual original-right directions."""
import json,hashlib,sys
from pathlib import Path
from fractions import Fraction as F
a,b=map(lambda p:Path(p).read_bytes(),sys.argv[1:])
def known(x,h):
    assert hashlib.sha256(x).hexdigest()==h
    return json.loads(x)
a=known(a,'cfb04e8352dbf6ea44f1509f594b2dbfd7e76f66fb7e70624d7d928164e1854d')
b=known(b,'26e1522ca111b71149fc8630c200e7964fc6774213ae684a8574e1f80f891c40')
A=F('1.938748')
# D=388^(-5/3)<1/20000. The high weighted root uses the parallelogram.
assert 388**5>20000**3 and (A*A/2+F(1,40000))*F('15.85')**2<F('21.73')**2
joint=F(0)
for j,S,limit,lw,hw in zip(range(97,101),(2830,2869,2909,2948),
    ('2.10e-14','3.68e-14','3.89e-14','4.37e-14'),
    ('.000198','.000047','.0000037','.00000075'),('.039224','.039292','.039351','.039400')):
    d=a[str(j)];T,W=F(d['tail_T_above']['128']),F(d['weak_hG_above192'])
    assert F('0.14')**3*388>1 and len(d['t97_192'])==96
    assert F('.14')*sum(max(abs(F(x)) for x in p)**2 for p in d['t97_192'])+F(d['tail_T_above']['192'])**2<470**2
    assert (1+(4*j)**2)**2<S**3
    eta=S*(F('21.73')*T+F('15.85')*W+F('1e-40')*470)
    assert eta<F(limit) and F(b[str(j)]['finite_weak_low'])<F(lw) and F(b[str(j)]['finite_weak_high'])<F(hw)
    joint+=eta**2
    print(j,'normalized-joint-remainder <',limit,' finite trial centre weak low/high <',lw,hw)
assert F('1.019')**2*joint<F('7.36e-14')**2
print('complete four projected coordinates after the original normalization: joint remainder < 7.36e-14')
