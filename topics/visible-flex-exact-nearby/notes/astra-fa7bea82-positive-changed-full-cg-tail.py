"""All natural labels of the CG Poisson return on the selected changed ordinary tail."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json,sys
from flint import arb,ctx
ctx.prec=192
w,p=map(Path,sys.argv[1:])
def check(path,n,h):
    b=path.read_bytes()
    assert len(b)==n and sha256(b).hexdigest()==h
check(w/'full-strip-poisson.json',900,'a0b7adaddb03bfd8e5f7f9b8491c58f5345d121783e95c6723a516fbb4b85078')
check(w/'true-original-cg-tail.json',610,'2e34579a8c3e0111e1c3480103bd2d9c05d0098e1f24e8540ec1de533af3cb4f')
check(p/'r316-selected-amplitude.txt',315,'21f31b67fbadaa39b3c547d3031ea0dd7e8f51545fd77b0602c81a876c1365b1')
def A(x):
    q=F(x)
    return arb(q.numerator)/q.denominator
def upper(x):
    y=int((x.upper()*10**15).ceil().unique_fmpz())
    return '%d.%015d'%divmod(y,10**15)
rho=(5831714953207175+arb(5).sqrt())/21212218271020390
sine={n:abs((arb.pi()*rho*n).sin()) for n in range(49,2049)}
assert all(s>0 for s in sine.values())
c=A('.983')/32
def angular(t):
    z=(t-c).exp();W=A('.839')*(48*t).exp()
    power=t.exp();s=power**49;h=z**49
    for j in range(49,2049,16):
        u=v=0
        for n in range(j,min(j+16,2049)):
            a=sine[n]
            u+=(s/((4*n)**3*a))**2
            v+=h/a
            s*=power;h*=z
        W+=(12044*(2*u).sqrt()).min(78*v)
    return W+272*39*z**2049*(1+2048*(1-z))/(1-z)**2
amp=A('1.374329')*A('1.00819');g=A('1.275676')
r1=amp*A('1.419623');qmax=amp*A('1.419623')**A('2/3')*A('.000625460')**A('1/3')
contour=[]
for to in map(A,('1/64','.014','.012','.010','.008','.006','.0045','.003','.002','.001')):
    gu=(192*to).exp()*A('.153033')/388
    for kappa in map(A,('.80','.9','.96','.985','.995','.999')):
        ti=to*A('.9')*kappa
        Z=((1+(A('.08')*A('1.11'))**2)*(A('1.1')*to-ti).sinh()/(A('.9')*(A('.9')*to-ti).sinh())).sqrt()
        assert gu<1 and ti<A('.9')*to
        contour.append((to,ti,amp*g*Z*(1+angular(ti)/4)/(1-gu)))
C=A(11*10**9)/A(6144)**A('7/6')
def weight(m):return (-A('.45')*(A(m).sqrt()-A(6144).sqrt()).max(0)).exp()
def halftail(j):
    m=4*j
    assert m>=6144 and A('.45')*A(m).sqrt()>5
    return weight(m)*A(m)**A('5/2')*(1+A(1)/m**2)**A('2/3')*qmax.min(r1/A(m)**A('1/3'))
blocks=[]
for j in range(97,16001,128):
    h=min(j+127,16000);lo=4*j;hi=4*h
    edges=[lo,hi]+([6144] if lo<6144<hi else [])
    co=[]
    for to,ti,b in contour:
        x=arb(0)
        for n in edges:x=x.max(A(n)**A('13/6')*weight(n)*(to*n/4).exp())
        co.append(x*b)
    blocks.append((j,h,co,halftail(j) if lo>=6144 else None))
assert blocks[0][0]==97 and blocks[-1][1]==16000 and all(a[1]+1==b[0] for a,b in zip(blocks,blocks[1:]))
out={}
for J in (7100,7350,7500,7600,7650,7700,7750,7900,8000,8100,8200,8300,8400,8500,8750,9000,10000,12000):
    ex=[(-ti*J).exp() for _,ti,_ in contour]
    sums=halftail(16001)**2
    for j,h,co,z in blocks:
        cost=co[0]*ex[0]
        for v,e in zip(co[1:],ex[1:],strict=True):cost=cost.min(v*e)
        if z is not None:cost=cost.min(z)
        sums+=cost**2
    out[str(J)]=upper(C*sums.sqrt())
result={'q_full':upper(qmax),'I_q':upper(r1),'weighted_alpha_at_014':upper(angular(A('.014'))),'natural_shells':len(blocks),'infinite_natural_from':16001,'joint_CG':out}
body=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
path=p/'r327-changed-CG-tail.json'
with path.open('xb') as f:f.write(body)
print('all changed CG',len(body),sha256(body).hexdigest(),body.decode().strip())
