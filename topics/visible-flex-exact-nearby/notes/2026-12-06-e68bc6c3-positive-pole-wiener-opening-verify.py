"""Exact bounds in the R466 cap contraction, using the two frozen rational traces."""
from fractions import Fraction as F
import json
from pathlib import Path

HERE = Path(__file__).with_name(Path(__file__).name.replace("-verify.py","-traces.json"))
alpha = 2 * (1-F(313,500)**2) - F(1,25)
beta = F(1,25) - (1-F(313,500)**2)
gamma = F(5,2)
assert alpha+beta/4 > 1 and (alpha+beta/4)**2 + beta > 0

def envelope(x):
    b = alpha+beta*x*x
    b2 = alpha+2*beta*x*x
    return 2*beta**2*x**4/(b*b2)

print("rho bound", float(envelope(F(1,2))))
assert envelope(F(1,2)) < F(1,20)
assert F(34,1000) + F(1,20)**2 + 5*F(1,20)**2/(1-F(1,20)) < F(1,20)
assert F(1,20)+5*F(1,20)*(2-F(1,20))/(1-F(1,20))**2 < F(591,1000)
for row in json.loads(HERE.read_text())["cuts"]:
    x = F(str(row["x"]))
    a = sum(abs(c)*F((16+j)**2,256*row["denominator"])
            for j,c in enumerate(row["cosine_numerators"],1))
    t = envelope(x)
    # Smallest certifying ball at this decimal resolution.
    unit = 10**8
    start = int(2*a*unit)
    for k in range(max(1,start),unit//20+1):
        r=F(k,unit)
        if 2*a+t*r+5*r*r/(1-r) <= r:break
    else: raise AssertionError("trace outside the certified contraction ball")
    d=t*r+5*r*r/(1-r)
    c=r*r/(gamma*(1-r))
    assert a < F(17,1000) and r <= F(1,20)
    print("cut",str(x),"A",float(a),"R",float(r),"normalized mixed error",float(d),
          "normalized mean error",float(c))
