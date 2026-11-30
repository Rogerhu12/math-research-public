"""Two-sided flux estimates for the actual nonlinear selected residual segment."""
import json
import os
import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch

import fourfold_codazzi_charged_selected_ordinary_source as src

tent=src.tent
LAMBDA=F(768,1000)
THETA=sorted({LAMBDA} | {LAMBDA*F(j,16) for j in range(1,16)} |
             {LAMBDA/(2**k) for k in (5,6,7,8,9,10)})
Z=1<<180
CUT=F(9,10)
END=F(25,8)
BOUND=F(4,10**13)
WINDOWS=[(CUT-2*F(1,40000),CUT+2*F(1,40000)),
         (CUT-2*F(1,2**18),CUT+2*F(1,2**18)),
         (CUT-F(1,100),CUT+F(1,100)),(END-F(1,100),END),
         (END-F(1,1000),END)]


def up(v):
    return F(tent.ceiling(v*Z),Z)


def dec(v,places=22):
    scale=10**places
    return str(F(tent.ceiling(v*scale),scale))


def get_cells(path):
    data=[]
    restore=tent.restore_grams
    def hold(arg):
        rows,card=restore(arg)
        data.extend(card)
        return rows,card
    with patch.object(tent,'restore_grams',hold):
        metric=src.read_metric(path)
    raw=src.read_source()
    metric=list(zip(metric,[(F(1),F('.83'))]+[x[:2] for x in data]))
    ix=0
    records=[]
    cuts=sorted({v for I in WINDOWS for v in I})
    for a,b,seg,cap,cases in raw:
        p=a
        while p<b:
            while metric[ix][0][1]<=p:
                ix+=1
            met,cert=metric[ix]
            l,r,w,h,g,off,q,mu=met
            lo,sig=cert
            e=min(r,b,*[v for v in cuts if p<v<=min(r,b)])
            assert l<=p<e
            def dual(x):
                H,L,m=x
                return w*((src.SHAPE*H)**2/h+(src.SHAPE*L)**2/g+
                          (q*m+src.SHAPE*off*L)**2/mu)
            j2=min((src.PEAK*cap)**2,max(map(dual,cases)))
            L2=1/g+off**2/mu
            km=1/max(1/h,L2)
            kp=1/max(src.SHAPE/h,src.SHAPE*L2+q/mu)
            records.append((p,e,up(j2),cap,km,kp,lo*sig))
            p=e
    assert ix==4650 and records[-1][1]==END and len(data)==4650
    return records,metric[-1][1][0]


def step(B,dt,j2,k):
    candidates=[]
    for theta in THETA:
        x=dt*(LAMBDA-theta)*k
        damping=1+x+x*x/2
        candidates.append(B/damping+dt*j2/theta)
    return up(min(candidates))


def main():
    event=os.environ['GITHUB_SHA']
    assert os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['GITHUB_REPOSITORY']==src.primitive.REPO
    paths=['README.md',str(tent.TOP/'README.md'),'.github/workflows/visible-exact-r159-selected-feedback-flux.yml']
    for m in (src,tent,tent.audit,tent.original,src.charged,src.primitive):
        paths.append(str(tent.TOP/'scripts'/Path(m.__file__).name))
    paths.append(str(tent.TOP/'scripts'/Path(__file__).name))
    def check():
        subprocess.run(['git','pull','--rebase','origin','main'],check=True)
        subprocess.run(['git','diff','--quiet',event,'HEAD','--',*paths],check=True)
        assert tent.sha(Path(src.__file__).read_bytes())=='e94a39f4143f7412e8d53c8c7fa3da9c49fa2547869e0b5cbd91c13fa6a90a96'
        head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
        print('SELECTED_FLUX_RULE_HEAD',head,flush=True)
        return head
    check()
    with tempfile.TemporaryDirectory() as d:
        cells,wRlo=get_cells(Path(d))
    # The first source cell is the uncertain root bracket. Give it all its forcing
    # and no damping (the minimizer at zero is theta=LAMBDA). The reverse
    # value on the uncertain bracket is not used by any reported window.
    dn={cells[0][0]:F(0)}
    for a,b,j2,G,km,kp,coef in cells:
        dn[b]=step(dn[a],b-a,j2,km)
    plus={END:F('2.95e-11')*BOUND**2}
    for a,b,j2,G,km,kp,coef in reversed(cells):
        plus[a]=step(plus[b],b-a,j2,kp)
    assert dn[cells[0][1]]>=0
    windows=[]
    for l,r in WINDOWS:
        cover=[row for row in cells if l<=row[0] and row[1]<=r]
        assert cover[0][0]==l and cover[-1][1]==r
        jit=src.sqrt112(sum((b-a)*jj for a,b,jj,*_ in cover))
        git=src.sqrt112(sum((row[1]-row[0])*row[3]**2 for row in cover))
        minw=min(row[6] for row in cover)
        fee=dn[l]+plus[r]
        E=(jit+src.sqrt112(jit**2+LAMBDA*fee))/LAMBDA
        X=src.sqrt112(E**2/minw)
        windows.append(dict(left=str(l),right=str(r),minus_left=dec(dn[l],40),plus_right=dec(plus[r],40),
                            local_charged_E=dec(E),local_raw_state_L2=dec(X),ordinary_source_L2=dec(git)))
    Y=src.sqrt112((BOUND**2+dn[END]/wRlo)/F('.20'))
    # The first window contains the entire R159 three-piece cutoff support.
    cut=F(200000)*(F(windows[0]['local_raw_state_L2'])+F(windows[0]['ordinary_source_L2']))
    out=dict(complete=True,event=event,latest_rule_checked_head=check(),cells=len(cells),
             true_terminal_even_raw_per_t=dec(Y),outer_negative_flux_per_t_sq=dec(dn[END],40),
             true_cut_even_raw_per_t=dec(cut),windows=windows,
             source_sha256=tent.sha(Path(__file__).read_bytes()),old_scientific_producer_calls=0)
    payload=src.primitive.canonical(out)
    print('SELECTED_FLUX_ACTUAL',payload.decode().rstrip(),flush=True)
    print('SELECTED_FLUX_SHA256',tent.sha(payload),flush=True)


if __name__=='__main__':
    main()
