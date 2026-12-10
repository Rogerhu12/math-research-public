"""Price the actual scalar pressure perturbation on the full material negative band."""
import argparse,gzip,hashlib,io,json
from pathlib import Path
from zipfile import ZipFile
from fractions import Fraction as F
from math import isqrt
import numpy as np

S=1<<160
def sqrt_up(x):
    t=isqrt((x.numerator*S*S)//x.denominator)
    return F(t+1,S)
def sha(b):return hashlib.sha256(b).hexdigest()
def actual(path,expected):
    s=path.read_bytes()
    if sha(s)!=expected:raise ValueError('incorrect original '+path.name)
    return s
def f(x):return F.from_float(float(x))
def dec(x):return float(x)
def run(base,rootout,output):
    raw=gzip.decompress((base/'r607-wave-clock-backup.json.gz').read_bytes());assert sha(raw)=='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599'
    c=sorted(json.loads(raw),key=lambda j:j['l']);cuts=np.array([a['r'] for a in c]);assert len(c)==3483
    qmax=[sqrt_up(max(F(),f(r['q'][1]))) for r in c]
    assert max(qmax)<F('.9695')
    case=base/'continuous-material-source-48462499655.zip';inputs=actual(case,'0f8993bbf60156b501634d70b0a90788293d3fa2339f509d7df10eccfe9d1024')
    with ZipFile(io.BytesIO(inputs)) as z:
        data=z.read('continuous-material-summary.json');assert sha(data)=='4f71430800fb06f83fe43ffddae31c11f765287d5c96ba7a4d89109232bf4eac'
        summ=json.loads(data);rows=[];hot=set()
        for name,h in summ['parts'].items():
            d=z.read(name);assert sha(d)==h
            with np.load(io.BytesIO(d)) as a:
                pairs=a['material'];ii=np.searchsorted(cuts,pairs[:,0],'right');val=a['costs'];ids=a['indices'];dt=pairs[:,1]-pairs[:,0]
                if name in ('central-physical-source-001.npz','central-physical-source-003.npz'):
                    pick=(dt*val[:,0]>2e-8)|(dt*val[:,1]>2e-7);hot.update(map(int,ii[pick]))
                for i,q,ab,v in zip(ids,ii,pairs,val[:,0],strict=True):
                    assert c[q]['l']<=ab[0]<ab[1]<=c[q]['r']
                    rows.append((int(i),q,(f(ab[1])-f(ab[0]))*f(v),f(ab[0]),f(ab[1])))
    assert len(rows)==13556 and len(set(r[0] for r in rows))==len(rows) and len(hot)==78
    cold=F();weighted=F();unknown=[];sideData=[[F(),F()] for _ in range(2)]
    for i,j,a,_,_ in rows:
        if j in hot:unknown.append((qmax[j],a));continue
        cold+=a;weighted+=qmax[j]*a;sideData[c[j]['side']][0]+=a;sideData[c[j]['side']][1]+=qmax[j]*a
    assert len(unknown)==564
    # Every unchanged summand is the same measured positive *upper price*,
    # and the new certificate sums those prices with 1e-8 upward padding.
    # On a changed row its new upper price cannot exceed its original upper.
    remaining=F('.00001701639')-cold;budget=remaining;assert budget>=0
    for factor,upper in sorted(unknown,reverse=True):
        used=min(remaining,upper);weighted+=factor*used;remaining-=used
        if not remaining:break
    assert remaining==0
    def local_central(left,right):
        # Allocate the single certified refined budget to the most expensive
        # eligible rows. Boundary-crossing rows may be kept whole.
        cost=F();changed=[]
        for _,j,a,l,r in rows:
            if l>=right or r<=left:continue
            if j in hot:changed.append((qmax[j],a))
            else:cost+=qmax[j]*a
        left_budget=budget
        for factor,a in sorted(changed,reverse=True):
            used=min(left_budget,a);cost+=factor*used;left_budget-=used
        return cost
    midlo=F('5.44');midhi=F('5.46')
    halves=[(f(c[0]['l']),midhi),(midlo,f(c[-1]['r']))]
    local=[local_central(l,r) for l,r in halves]
    zraw=actual(rootout/'retained-held-numerator.npz','cff59e55560dddc492f55868a0ebe386ba5b769468985a6d92e376075c7b79a2')
    exterior=F()
    def add(l,r,v):
        nonlocal exterior
        l,r,v=map(f,(l,r,v));exterior+=(r-l)*v
        for i,(a,b) in enumerate(halves):local[i]+=max(F(),min(r,b)-max(l,a))*v
    with np.load(io.BytesIO(zraw)) as z:
        rows=z['rows'];cap=z['rootCaps'];assert len(rows)==7950 and len(cap)==182
        for row,v in zip(rows,z['price'],strict=True):add(row[3],row[4],v)
        for side,j,a,b,v,_ in cap:add(a,b,v)
    # For each real T12 half use the full-band length as a strictly larger
    # upper bound; consequently we do not need to identify clock.side with
    # the energy comparison's middle section.
    speed=F('7.526')/(F('.630')*F(1,sqrt_up(1/F('.630'))))
    mass=speed*(weighted+exterior);whole=f(c[-1]['r'])-f(c[0]['l']);us=F('144.647')*whole;uc=F('3031.433')*F('1.019114799')
    K=mass*sqrt_up(us*us/2+uc*uc/4)
    assert K<F('.2604270')
    ms,mn=[v*speed for v in local]
    # Use 1/sqrt(2)=sqrt(2)/2 with an upward square root.
    ls=F('144.647')*(midhi-halves[0][0])*ms*sqrt_up(F(2))/2
    ln=F('47.444')*(halves[1][1]-midlo)*mn*sqrt_up(F(2))/2
    off=uc*sqrt_up(ms*mn)
    q2=ls*ls+ln*ln+off*off
    tight=sqrt_up((q2+sqrt_up(q2*q2-4*ls*ls*ln*ln))/2)
    # Exact inverse of the 2x2 triangular nonnegative majorant.
    rs=1/(1-ls);rn=1/(1-ln);rc=off*rs*rn
    r2=rs*rs+rn*rn+rc*rc
    inv=sqrt_up((r2+sqrt_up(r2*r2-4*rs*rs*rn*rn))/2)
    assert tight<1 and inv<1/(1-tight)
    report={'centralRows':13556,'refinedRows':len(unknown),'priorUpperOnUnchanged':dec(cold),'budgetForChanged':dec(budget),'weightedCentralUpper':dec(weighted),'physicalExteriorUpper':dec(exterior),'inversePrincipal':dec(speed),'wholeMass':dec(mass),'fullVolterra':dec(K),'inverse':dec(1/(1-K)),'trueSourceDWR':dec(1+K),'clockHalfOnlyUnchanged':[[dec(x) for x in y] for y in sideData]}
    report.update(halfMassUpper=[dec(ms),dec(mn)],localCore=[dec(ls),dec(ln)],oppositeCore=dec(off),twoHalfVolterra=dec(tight),triangularInverse=dec(inv))
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),sha(output.read_bytes()))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('base',type=Path);a.add_argument('rootout',type=Path);a.add_argument('output',type=Path);p=a.parse_args();run(p.base,p.rootout,p.output)
