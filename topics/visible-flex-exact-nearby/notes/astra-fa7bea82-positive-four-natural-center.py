"""Signed common-shear root subtraction against the original 32 physical stable trial columns."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json,sys,argparse
import numpy as np
src=Path(__file__).with_name('astra-fa7bea82-positive-four-natural-stable.py')
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='e7ba870233c0180d2e6f5b12f49d7dc35064efa265dd5e49273329b1fa9f8a4c'
pp=argparse.ArgumentParser()
for k in ('short','anchors','previous','output'):pp.add_argument(k,type=Path)
opts=pp.parse_args()
# The same 112-source admission and exact delta/mean root operations. No previously
# certified bulk or root-tail target is repeated here.
sys.argv=[str(src),str(opts.short),str(opts.output)]
exec(compile(raw.split(b'ret={}')[0],str(src),'exec'))
prior=opts.previous.read_bytes();assert sha256(prior).hexdigest()=='cfb04e8352dbf6ea44f1509f594b2dbfd7e76f66fb7e70624d7d928164e1854d'
prior=json.loads(prior)
anchor=opts.anchors
cubes=[]
for nm,dig in [('common_root_lower_192','eab7884711212b1ef70adae892b3f0ff6b0371d74e35e8fd6bb47f1c5ee928f2'),('common_root_upper_192','1fab7277cb62337129044ceb2eea247b88faea812e067433c437714439e15e47')]:
    ss=(anchor/nm/'0.bin').read_bytes();assert len(ss)==394240 and sha256(ss).hexdigest()==dig
    cubes.append(np.frombuffer(ss,'<f8').reshape(385,128))
lo,hi=cubes;assert np.array_equal(lo[192:],hi[192:]) and np.all(lo<=hi)
import math
def dy(x):return exact(F(float(x)))
G=[[dy(lo[r,k]).union(dy(hi[r,k])) for k in range(96,128)] for r in range(385)]
for m in range(97,193):
    for k in range(96,128):
        d=F(float(lo[192+m,k]))-int(m==k+1)
        assert 4*m*F(float(lo[m-1,k]))**3<=d**3<=4*m*F(float(hi[m-1,k]))**3
acc={}
for j in range(97,101):
    n=arb(4*j);nu=n**exact(F(11,6));blo,bhi=sign[str(j)][0][0]
    ends=[]
    for be in (blo,bhi):
        beta=exact(F(be));Y,Yt=Ai+beta*Bi,Aip+beta*Bip
        aa,he,ni=n**exact(F(-2,3))*Y,n**-2*Yt,1/n
        w,J=O.bind_coefficients(w0,j0,j,j,1);b=w.b
        reduced=b.P(Column(ga.scale(he)))
        inp=b.P(Column(da.scale(aa)+a1.scale(aa*ni)+dg.scale(he)-ga.scale(cc*v0*aa*ni**2)))
        inp=b.add(inp,b.scale(-1,b.T(nb0,Column(Field.scalar(aa)))),b.scale(-1,w.Bop(reduced)))
        pure=(cc*Yt+(ra0-ob0)*aa)*ni/acb(0,w.eta)
        col=J._signed_formula(b.add(inp,b.scale(-1,w.L(Column(Field.scalar(pure))))))
        val=arr['w1b'][0]
        def ev(l):
            k=l-j-val.lo
            return nu*((aa if l==j else 0)+he*((val.c[k] if 0<=k<len(val.c) else 0)+(v0 if l==j else 0)))
        def od(l):return nu*(as_ball(col,j,l)+(pure if l==j else 0))
        u=[-(od(l)-od(-l)).imag for l in range(1,193)]
        v=[(ev(l)+ev(-l)).real for l in range(1,193)]
        ts=[v[l-1]-(4*arb(l))**exact(F(1,3))*u[l-1] for l in range(97,193)]
        T=ts[:32];h=[sum(g*t for g,t in zip(row,T)) for row in G]
        du=[h[i]-u[i] for i in range(96)];dv=[h[193+i]-v[i] for i in range(192)]
        for l in range(97,193):
            # The exact cube selects u=(v-t)/(4l)^(1/3): subtract the same
            # physical stable on 97:128 before introducing any interval.
            rr=arb(0) if l<=128 else ts[l-97]
            du.append((dv[l-1]+rr)/(4*arb(l))**exact(F(1,3)))
        ends.append(du+[h[192]]+dv)
    both=[a.union(b) for a,b in zip(*ends)]
    # Tiny dyadic interval results can be used directly in further signed propagation.
    bb=[box(a) for a in both]
    def norm(weight):
        return sum(exact(weight(i))*(a.upper()**2) for i,a in enumerate([abs(x).upper() for x in both])).upper().sqrt()
    def part(first,last,typ):
        s=arb(0);u,v=both[:192],both[193:]
        for l in range(first,last+1):
            m=4*arb(l)
            s+=abs(u[l-1]).upper()**2*(1+m**2)**exact(F(-2,3))
            s+=abs(v[l-1]).upper()**2/(1+m**2)
        if first==1:s+=abs(both[192]).upper()**2
        return box(s.upper().sqrt())[1]
    acc[str(j)]={'trial_minus_hG':bb,'finite_weak_low':part(1,96,0),'finite_weak_high':part(97,192,0)}
    print(j,'joined finite weak low/high',*[float(F(acc[str(j)][k])) for k in ('finite_weak_low','finite_weak_high')],flush=True)
out=(json.dumps(acc,sort_keys=True,separators=(',',':'))+'\n').encode();opts.output.write_bytes(out)
print(len(out),sha256(out).hexdigest())
