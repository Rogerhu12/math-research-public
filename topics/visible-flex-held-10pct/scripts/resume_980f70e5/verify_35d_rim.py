"""Check same-center slope, slope derivative and both Darboux budgets on the entire circle with exact dyadic inputs."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import argparse,hashlib,json
import numpy as np

def add(p,q,sign=1):
    return [(p[i] if i<len(p) else 0)+sign*(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))]
def scale(p,a):return [a*v for v in p]
def mul(p,q):
    r=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):r[i+j]+=a*b
    return r
def deriv(p):return [i*p[i] for i in range(1,len(p))]
def poly(v):
    lo=[Q(1)];cur=[Q(0),Q(1)];p=scale(lo,v[0])
    for a in v[1:]:
        p=add(p,scale(cur,a));lo,cur=cur,add([Q(0)]+scale(cur,2),lo,-1)
    return p
def power_to_bernstein(p):
    # First t=2u-1, then u^j=sum C(k,j)/C(n,j) Bernstein_k^n(u).
    n=len(p)-1
    c=[(2**j)*sum((p[i]*comb(i,j)*((-1)**(i-j)) for i in range(j,n+1)),Q(0)) for j in range(n+1)]
    return [sum((c[j]*Q(comb(k,j),comb(n,j)) for j in range(k+1)),Q(0)) for k in range(n+1)]
def halves(b):
    lo=[];hi=[]
    while len(b)>1:
        lo.append(b[0]);hi.append(b[-1]);b=[(u+v)/2 for u,v in zip(b,b[1:])]
    return lo+b, b+hi[::-1]
def upper_lower(p,precision=Q(1,10000)):
    arr=[power_to_bernstein(p)];lower=Q(0);count=0
    while True:
        lower=max(lower,max(max(abs(b[0]),abs(b[-1])) for b in arr))
        upper=max(lower,max(max(map(abs,b)) for b in arr))
        if upper<=lower*(1+precision):return lower,lower*(1+precision),count
        nxt=[]
        for b in arr:
            if max(map(abs,b))>lower*(1+precision):nxt.extend(halves(b));count+=1
        if not nxt:return lower,lower*(1+precision),count
        arr=nxt
        assert count<30000
def positive(p):
    todo=[power_to_bernstein(p)];count=0
    while todo:
        b=todo.pop()
        if min(b)>0:continue
        assert max(b)>0 and b[0]>0 and b[-1]>0,'An asserted strict signed polynomial failed'
        todo.extend(halves(b));count+=1
        assert count<30000
    return count
def value(p,t):
    a=Q(0)
    for q in p[::-1]:a=a*t+q
    return a
def q(v):return Q(float(v))
def vector(a):return list(map(q,a))
def dot(a,b):return sum((q(x)*y for x,y in zip(a,b,strict=True)),Q(0))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    ag=argparse.ArgumentParser()
    for k in ('paid','target','design','out'):ag.add_argument('--'+k,type=Path,required=True)
    a=ag.parse_args();root=a.paid;fp=root/'annulus/field-001.npz';packet=root/'columns/macro-columns.npz'
    r=json.loads((root/'columns/receipt.json').read_bytes());des=json.loads(a.design.read_bytes());tar=json.loads(a.target.read_bytes())
    assert des['target_sha256']==sha(a.target) and des['source_columns']==sha(packet)==r['guard_and_column_packet']
    assert des['actual_center']==sha(fp)==r['field'] and des['source_45']==sha(root/'columns/receipt.json')
    with np.load(fp) as f:O=vector(np.r_[f['coefficients'],f['Hphysical']])
    delta=[q(float.fromhex(i))-u for i,u in zip(tar['coefficients_hex']+tar['target_height_hex'],O,strict=True)]
    m=32; H=poly([Q(0)]+O[13:]);dH=poly([Q(0)]+delta[13:])
    tt=[Q(0),Q(1)];sin2=[Q(1),Q(0),Q(-1)]
    def angular2(h):return add(scale(mul(sin2,deriv(deriv(h))),4),scale(mul(tt,deriv(h)),4),-1)
    sides=[]
    with np.load(packet) as z:
        w=q(z['background_slope'].item());R=q(z['radius'].item());h=R/(1+w*w)
        for v,j in ((z['value'],np.c_[z['columns'],z['Jphysical']]),(z['actual_shoulder_values'],np.c_[np.zeros((98,13)),z['actual_shoulder_jacobian']])):
            val=vector(v);change=[dot(a,delta) for a in j]
            def coefficients(t):return poly([t[2*m]]+t[:m]),poly([t[2*m+1]]+t[m:2*m])
            p,A=coefficients(val);dp,dA=coefficients(change)
            c=add(angular2(H),scale(add([w],p),h));dc=add(angular2(dH),scale(dp,h))
            b=add(deriv(p),scale(deriv(H),1/R),-1);db=add(deriv(dp),scale(deriv(dH),1/R),-1)
            e=add(mul(A,c),scale(mul(sin2,mul(b,b)),4),-1)
            de=add(add(mul(dA,c),mul(A,dc)),scale(mul(sin2,mul(b,db)),8),-1)
            eq=add(mul(dA,dc),scale(mul(sin2,mul(db,db)),4),-1)
            sides.append((p,dp,c,dc,e,de,eq))
    pa,pb=sides;gap=add(pb[0],pa[0],-1);dGap=add(pb[1],pa[1],-1);final=add(gap,dGap)
    def squaremixed(f):return scale(mul(sin2,mul(deriv(f),deriv(f))),4)
    rows=[]
    for name,base,post,power in [('slope',gap,final,1),('mixed',squaremixed(gap),squaremixed(final),2)]:
        lo0,hi0,b0=upper_lower(base);lo1,hi1,b1=upper_lower(post);cap=Q(79,100)
        assert hi1<cap**power*lo0
        rows.append(dict(name=name,baseline_interval=list(map(str,[lo0,hi0])),target_interval=list(map(str,[lo1,hi1])),
             power=power,ratio_ceiling=str(cap),ratio_upper_approx=float(hi1/lo0)**(1/power),subdivisions=[b0,b1]))
    den=add(pb[2],pb[3]);num=add(add(pb[4],pb[5]),add(pa[4],pa[5]),-1)
    assert positive(den)>=0
    cap=Q(7,10**8)
    segments=[positive(add(scale(den,cap),num,i)) for i in (-1,1)]
    exact=add(num,add(pb[6],pa[6],-1));witness=max((Q(i,128) for i in range(-128,129)),key=lambda t:abs(value(exact,t))/value(den,t))
    actual=abs(value(exact,witness))/value(den,witness)
    assert actual>Q(2,10**6) and cap<q(des['chosen']['source_independent_upper'])
    rec=dict(field=sha(fp),physical_45=sha(packet),target=sha(a.target),design=sha(a.design),sources=sha(Path(__file__)),arc='t=cos(2 theta) in [-1,1]',slope_tests=rows,
           independent_linear=dict(upper=str(cap),positive_subdivisions=segments),independent_full_affine=dict(t=str(witness),lower=str(actual),approx=float(actual)),
           scope='Exact rational conclusions on the binary64 finite physical columns at the keep center. Original nonlinear recorrection and its physical shoulder are measured separately.')
    a.out.write_text(json.dumps(rec,indent=2)+'\n')
    print([(item['name'],item['ratio_upper_approx']) for item in rows],float(cap),float(actual),str(witness),flush=True)
if __name__=='__main__':main()
