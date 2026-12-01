"""All high natural inputs priced by a certified continued-fraction sieve on the original ordinary axes."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from math import gcd,inf,nextafter
import gzip,json,sys
from flint import arb,ctx
top,r271,r281,r293,r300,out=map(Path,sys.argv[1:7])
model=top/'notes/astra-fa7bea82-physical-cayley-shear.py'
code=model.read_bytes();assert sha256(code).hexdigest()=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
namespace={'__file__':str(model)};sys.argv[1]=str(r271)
exec(compile(code[:code.index(b'cuts = [97,')],str(model),'exec'),namespace);ctx.prec=256
q=namespace['exact'];rho=namespace['rho'];pi=namespace['pi'];nu=namespace['nu']
def read(path,sha):
    data=path.read_bytes();assert sha256(data).hexdigest()==sha;return data
chart=json.loads(read(r281,'c3e2d35315e6e2d370fb2bccaa6440f9fc76ad1377abf74457adb2b994d4b1f0'))
br=json.loads(read(r293,'3f3919386aac13dbb2163177046df265d32e47a48656f7356ca161005e9f6421'))
source=json.loads(read(r300,'aa30598741d19ba5571faadbee6d276b33702e08ae8465b78e5fa42c3ccf6560').splitlines()[-1])
def up(x):return nextafter(float(arb(x).upper()),inf)
J=2**20+1;end=2**48;floor=Q(1,1000);g=q('1.275676')
assert g*512/J<q(floor) and q('.600000001')*(q(J)/end)**q(Q(1,3))<q(floor)
assert nu.upper()<q('36.957') and (1/q(floor)+q('12.786868')+nu)/8<132
# A denominator q <= L < q' for each dyadic L, with the actual same quadratic irrational.
rows=[];x=rho;p0,p1=0,1;q0,q1=1,0
while q1<=end:
    a=x.floor().unique_fmpz();assert a is not None;a=int(a)
    p0,p1=p1,a*p1+p0;q0,q1=q1,a*q1+q0
    assert gcd(p1,q1)==1;rows.append((p1,q1))
    rem=x-a;assert rem>0;x=1/rem
bands={};scored=[];visits=0
ret0=set(br['signed_original_axis_order'][:7])
assert ret0=={401,692,150,190,110,99,1314}
paid=namespace['paid']['bounds'];starts=list(map(int,paid));checkset=set()
for sh in range(9,48):
    L=2**sh;U=2*L-1
    i=max(i for i,(p,d) in enumerate(rows) if d<=L)
    p,d=rows[i];dn=rows[i+1][1];delta=abs(rho-q(Q(p,d))).upper()
    assert delta<q(Q(1,d*dn))
    lo=-int(q(Q(4*d*132,L)+Q(8*L,dn)).upper().ceil().unique_fmpz())
    candidates=[]
    for h in range(lo,-lo+1):
        if (h+d)%4:continue
        residue=((h+d)//4)*pow(p,-1,d)%d
        j=L+(residue-L)%d
        candidates.extend(range(j,U+1,d))
    assert len(candidates)==len(set(candidates));bands[str(sh)]=len(candidates)
    for k in candidates:
        visits+=1
        if k in ret0:continue
        n=arb(4*k);theta=pi*(rho*k-q(Q(1,4)))+(nu/n).atan()
        s,c=theta.sin_cos();maxi=max(j for j in starts if j<=k);bound=paid[str(maxi)]
        # All 2449 available starts were certified in R271 for the full following frequency tail.
        shear=min(q(bound[1]),q(bound[3])/n**q(Q(4,3)),q(bound[4])/n**2)
        factor=(1+(nu/n)**2).sqrt();gap=(abs(s).lower()-shear*abs(c).upper()).lower()
        gl=g if k>2**20 or k<=65536 else q('.592669')
        if k>=2**34:gl=q('.600000001')
        if gap>0:gl=min(gl,(1/(n*factor*gap)).upper())
        elif k<65537:
            exactgap=abs(s+namespace['signed_shear'](k)*c).lower();assert exactgap>0
            gl=min(gl,(1/(n*factor*exactgap)).upper())
        weight=gl*(q(k)/J if k<J else (q(J)/k)**q(Q(1,3)))
        if weight.upper()>q(floor):
            assert k not in checkset;checkset.add(k);scored.append((up(weight),k))
# Finite budget scores are genuine upper binary64 values; use their exact rational values when consuming them.
scored.sort(reverse=True)
blob=json.dumps(scored,separators=(',',':')).encode();out.write_bytes(gzip.compress(blob,compresslevel=9,mtime=0))
err=q(br['full_primitive_difference']);r1=q(chart['r1'])
plus=q('1.0251').sqrt();m=q('.9749');H=m**q(Q(-3,2))+q('.162')/(388*m**q(Q(5,2)))
minus=q('1.013')**q(Q(2,3))*H**q(Q(1,3))
# The two original inputs are disjoint; the outputs need not be orthogonal.
def price(k):
    left=q(floor);right=q(floor)
    for y,j in scored[k:]:
        if j<J:left=max(left,q(y))
        else:right=max(right,q(y))
    new=err+((plus*left)**2+(minus*right)**2).sqrt()
    # R300's ordered right price multiplies its original certified r1 exactly once.
    fee=[up(q(a)*new/r1) for a in source['normalized']]
    return [up(left),up(right),up(new),*fee,up(q(source['total'])*new/r1)]
sizes=sorted(set(min(n,len(scored)) for n in (0,1,4,16,32,64,128,256,512,1024,2048,4096,8192,len(scored))))
print(json.dumps(dict(original_retained=sorted(ret0),J=J,last=end-1,first=512,threshold=str(floor),dyadic_candidate_counts=bands,
    visited=visits,score_count=len(scored),axis_json_sha=sha256(blob).hexdigest(),gzip_sha=sha256(out.read_bytes()).hexdigest(),
    fields=['low_weight','high_weight','new_primitive_multiplier','local','postJ','mean','whole_infinite'],
    table={str(k):price(k) for k in sizes},largest=scored[:16]),sort_keys=True,separators=(',',':')),flush=True)
