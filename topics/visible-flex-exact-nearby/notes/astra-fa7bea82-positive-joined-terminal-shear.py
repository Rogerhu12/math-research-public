"""The four original short-terminal Airy shears from a whole analytic transfer."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys,json
src=Path(__file__).with_name('astra-fa7bea82-positive-four-natural-stable.py')
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='e7ba870233c0180d2e6f5b12f49d7dc35064efa265dd5e49273329b1fa9f8a4c'
# Admit the original true scalar and signed fields and existing four-shear enclosure.
exec(compile(raw.split(b'ret={}')[0],str(src),'exec'))
from flint import arb
pre=repo/'topics/visible-flex-exact-nearby/notes/common_radial_potential_budget_ci/run-43685624307-1/execution.json'
pp=pre.read_bytes();assert len(pp)==27645 and sha256(pp).hexdigest()=='d4c48d613cad95a3ad67ccb965acc2e76dc4e7786634a6234850667607ea08e9'
d=json.loads(pp);case=d['actual_scientific_receipt']['cases'][-1]
rc=exact(F(7,10000));L=exact(F(1,2000));rho=exact(F(4,3));N=176
assert case['proved'] and case['complete'] and arb(case['reference_image']['complete_image_disk_radius_lower']['ball']).lower()>rc
assert arb(case['complete_modulus_upper']['V']['ball']).upper()<276
assert arb(case['complete_modulus_upper']['V_TT']['ball']).upper()<3830956
# For |x|<=rho the row-sum of (0,1; L^3 n^2 x - L^2 V,0) is at most 1.
assert L**3*400**2*rho+L**2*276<1 and rho*L<rc
err0=rho.exp()*rho**(-N)/(1-1/rho)
err1=rho.exp()*rho**(-N)*(N/(1-1/rho)+(1/rho)/(1-1/rho)**2)
out={}
for j in range(97,101):
    n=arb(4*j);k=n**exact(F(-2,3));h=L/k
    co=ref.scaled_potential(c,j,j);assert len(co)==13
    v=[f*(L/exact(ref.R))**i for i,f in enumerate(co)]
    # Bound V(Lx) order i using the genuine complex V_TT disk.
    for i in range(len(v),N-2):
        e=3830956*L**2*(L/rc)**(i-2)/(i*(i-1))
        v.append(arb(0,e.upper()))
    q=[-L**2*y for y in v];q[1]+=L**3*n**2
    def fundamental(a,b):
        y=[arb(a),arb(b)]
        for m in range(N-2):
            y.append(sum(q[l]*y[m-l] for l in range(m+1))/((m+1)*(m+2)))
        return sum(y)+arb(0,err0.upper()),sum(i*y[i] for i in range(1,N))+arb(0,err1.upper())
    f,df=fundamental(1,0);g,dg=fundamental(0,1)
    assert (f*dg-g*df).contains(1)
    A=h.airy_ai();dA=h*h.airy_ai(derivative=1)
    y0=dg*A-g*dA;yd=(-df*A+f*dA)/h
    a=arb.pi()*(Bip*y0-Bi*yd);b=arb.pi()*(Ai*yd-Aip*y0)
    assert a.lower()>0
    z=box(b/a);old=sign[str(j)][0][0]
    assert F(old[0])<=F(z[0])<=F(z[1])<=F(old[1])
    out[j]=z
    print(j,'shear',float(F(z[0])),float(F(z[1])),'width',float(F(z[1])-F(z[0])),flush=True)
payload=(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n').encode()
dest.write_bytes(payload)
print(len(payload),sha256(payload).hexdigest())
