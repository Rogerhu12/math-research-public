"""Selected uncorrected source measured against the complete charged positive dual."""
import hashlib
import json
import os
import subprocess
import tempfile
import threading
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch

import fourfold_codazzi_charged_root_tent as tent
import fourfold_codazzi_free_root_mean_gram as charged
import fourfold_codazzi_selected_positive_primitive_receipt as primitive

PEAK=F('4.70032')
SHAPE=F(9,8)
Z=primitive.D
G0=288
LOW=[*range(64),*range(289,353)]
HIGH=[*range(64,288),*range(353,577)]
Y=primitive.Y
YDEN=Y.denominator**3
POW=[Y.numerator**p*Y.denominator**(3-p) for p in range(4)]
DEC=10**18


def root112(n):
    import math
    r=math.isqrt(n)
    return r+(r*r<n)


def ceil112(v):
    return F(tent.ceiling(v*Z),Z)


def sqrt112(v):
    return F(root112(tent.ceiling(v*Z**2)),Z)


def show(v):
    return str(F(tent.ceiling(v*DEC),DEC))


def read_source():
    table=[]
    orig=primitive.payload
    def capture(packet):
        data,raw=orig(packet)
        if len(data)==11:
            ix,j,k,l,r,seg,C,E,b,src,cap=data
            assert ix==len(table)
            left,right=F(l),F(r)
            dt=right-left
            a=[0]*577
            unused=src[0]
            for p in range(4):
                for j in range(577):
                    # Lower spending from this individual power and harmonic.
                    lo=max(0,abs(C[p][j])-E[p][j])*dt.denominator//dt.numerator
                    unused-=lo*(1 if j==G0 else 2)
                    a[j]+=POW[p]*lo
            assert unused>=0
            a=[-((-v)//YDEN) for v in a]
            def base(ids):
                return 2*sum(a[j]**2 for j in ids),max(a[j] for j in ids)
            ls,lm=base(LOW)
            hs,hm=base(HIGH)
            # An integral odd slack unit may go to one half of a paired coefficient.
            # Include it by upward integer square root of four times the squared norm.
            def hi_norm(s,m,b):
                return F(root112(4*s+8*m*b+2*b*b),2*Z)
            L,H=hi_norm(ls,lm,0),hi_norm(hs,hm,0)
            m=F(a[G0],Z)
            cases=[(H,L,m+F(unused,Z)),(hi_norm(hs,hm,unused),L,m),
                   (H,hi_norm(ls,lm,unused),m)]
            table.append((left,right,seg,F(src[0],Z),cases))
        return data,raw
    with patch.object(primitive,'payload',capture):
        receipt=primitive.receive(threading.Event())
    assert receipt['all_original_job_log_bytes']==19396957
    assert receipt['all_original_job_log_sha256']=='658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab'
    assert receipt['terminal_actual_sha256']=='97b8432e4bfc81e07ed1ceabbfd07ea86e20d1e2332f5de32b72459ce9141f3f'
    assert len(table)==4656
    return table


def read_metric(dest):
    rows,card=tent.restore_grams(dest)
    mask=json.loads((dest/'mask.json').read_bytes())
    ans=[(tent.ROOT_LO,tent.BODY,F(1),F('.83'),F('.83'),F(0),
          F('.500576'),F(27))]
    lo=hi=F(0)
    for row,rec,line in zip(rows,card,mask):
        i=row[0]
        a,b=F(row[1]),F(row[2])
        assert line[0]==i
        s=line[1]
        newlo=charged.lo(lo+s*(b-a)*F(row[3][0]))
        newhi=charged.hi(hi+s*(b-a)*F(row[3][1]))
        w=charged.exp_pair(max(hi,newhi))[1]
        _,_,g,V,h=rec
        # qmax is the independently checked uniform R156 bound.
        ans.append((a,b,w,h,g,sqrt112(V/g),F('.825182'),F(1)))
        lo,hi=newlo,newhi
    assert len(ans)==4651
    return ans


def work(sources,metric):
    ix=0
    acc=[F(0)]*3
    raw=[F(0)]*3
    allocation=[F(0)]*3
    overlaps=0
    for a,b,s,g0,cases in sources:
        p=a
        while p<b:
            while metric[ix][1]<=p:
                ix+=1
            l,r,w,h,g,off,q,mu=metric[ix]
            e=min(r,b)
            assert l<=p<e
            dx=e-p
            def bound(x):
                H,L,m=x
                return w*((SHAPE*H)**2/h+(SHAPE*L)**2/g+(q*m+SHAPE*off*L)**2/mu)
            old=PEAK**2*g0**2
            # Subdividing a source interval changes the metric only.
            value=min(old,max(map(bound,cases)))
            j=s+1
            acc[j]+=ceil112(dx*value)
            raw[j]+=ceil112(dx*g0**2)
            allocation[j]+=ceil112(dx*old)
            p=e
            overlaps+=1
    assert ix==4650 and p==F(25,8)
    ans=lambda v:dict(bracket=show(sqrt112(v[0])),inner=show(sqrt112(v[1])),
                      outer=show(sqrt112(v[2])),whole=show(sqrt112(sum(v))))
    raw_reference=F('7.044651e-8')
    return dict(switched_intersections=overlaps,charged_source_dual_J=ans(acc),
                primitive_raw_A0=ans(raw),piecewise_PEAK_times_A0=ans(allocation),
                independent_R141_R156=show(PEAK*raw_reference),
                paid_min_J=show(min(sqrt112(sum(acc)),PEAK*raw_reference)))


def rules(event):
    paths=['README.md',str(tent.TOP/'README.md'),'.github/workflows/visible-exact-r156-selected-source-dual.yml',
           str(tent.TOP/'scripts'/Path(__file__).name)]
    for m in (tent,charged,tent.audit,tent.original,primitive):
        paths.append(str(tent.TOP/'scripts'/Path(m.__file__).name))
    subprocess.run(['git','pull','--rebase','origin','main'],check=True)
    subprocess.run(['git','diff','--quiet',event,'HEAD','--',*paths],check=True)
    assert tent.sha(Path(charged.__file__).read_bytes())=='4f49fe8ee8b24265adfe1dfce2f79523c59e40b2acc18e830b518b38ef75b8a6'
    head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    print('CHARGED_SELECTED_SOURCE_RULE_HEAD',head,flush=True)
    return head


def main():
    event=os.environ['GITHUB_SHA']
    assert os.environ.get('GITHUB_REPOSITORY')=='Rogerhu12/math-research-public'
    assert os.environ.get('GITHUB_RUN_ATTEMPT')=='1' and os.environ.get('GITHUB_ACTIONS')=='true'
    rules(event)
    with tempfile.TemporaryDirectory() as d:
        metric=read_metric(Path(d))
        source=read_source()
        result=work(source,metric)
    latest=rules(event)
    result.update(complete=True,latest_rule_checked_head=latest,event=event,primitive_intervals=4656,
                  charged_gram_body_rows=4650,old_scientific_producer_calls=0,
                  source_sha256=tent.sha(Path(__file__).read_bytes()))
    data=primitive.canonical(result)
    print('CHARGED_SELECTED_SOURCE_RESULT',data.decode().rstrip(),flush=True)
    print('CHARGED_SELECTED_SOURCE_SHA256',hashlib.sha256(data).hexdigest(),flush=True)


if __name__=='__main__':
    main()
