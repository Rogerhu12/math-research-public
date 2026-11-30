"""New endpoint reception of the actual moving selected source at every permitted nonlinear geometry."""
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch
import gzip
import hashlib
import json
import math
import os
import subprocess
import threading

from flint import arb,ctx
import fourfold_codazzi_selected_positive_primitive_receipt as prim

TOP=Path('topics/visible-flex-exact-nearby')
OLD='7c130fb94528de8f003a43e7049fb42768a64eec'
NATIVE=TOP/'notes/2026-11-14-R133-final-physical-cap-linear-module-r09-v2-native.json.gz'
WF='.github/workflows/visible-exact-selected-cap-endpoint-forcing.yml'
CT=TOP/'notes/2026-11-30-selected-cap-endpoint-forcing-contract.md'
L=F(9,10);R=F(25,8)
def exact(x):
    x=F(x)
    return arb(x.numerator)/x.denominator
def upper(x):return F.from_float(math.nextafter(float(x.upper()),math.inf))
def low(x):return F.from_float(math.nextafter(float(x.lower()),-math.inf))
def emit(label,row):
    raw=prim.canonical(row)
    print(label,raw.decode().strip(),flush=True)
    return prim.sha(raw)
def show(x):
    s=10**24
    return str(F(-((-x.numerator*s)//x.denominator),s))


def get_rates():
    raw=subprocess.check_output(['git','show',OLD+':'+str(NATIVE)])
    assert prim.sha(raw)=='ad6efc2a226131245ff4197a0b5da2843578224368a340f7a50d383c03a1819b'
    cap=json.loads(gzip.decompress(raw))
    assert cap['complete'] and cap['complete_unknown_Fourier_modes'] and cap['whole_original_eta']
    assert cap['kind']=='actual_final_physical_cap_linear_module_v1' and cap['exact_interval']==[str(L),str(R)]
    assert cap['candidate_sha256']=='ac1d5b98fbe77294c363e0a766c4322e8dd8c2024ef839d548f930c70330a413'
    out=[]
    for row in cap['reference_rows']:
        a,b=map(F,row['interval']);sc=low(arb(row['bounds']['C_rate']['lower']))
        assert a<b and sc>F('.86') and a==(out[-1][1] if out else L)
        out.append((a,b,sc))
    assert len(out)==cap['native_reference_rows']==949 and out[-1][1]==R
    return out


def get_source():
    out=[];original=prim.payload
    def receive(packet):
        row,raw=original(packet)
        if len(row)==11 and row[5]==1:
            i,j,p,l,r,seg,C,E,b,src,cap=row
            assert i==3309+len(out) and F(l)==(out[-1][1] if out else L)
            out.append((F(l),F(r),F(src[0],prim.D)))
        return row,raw
    with patch.object(prim,'payload',receive):
        rec=prim.receive(threading.Event())
    assert len(out)==1347 and out[-1][1]==R
    assert rec['all_original_job_log_bytes']==19396957 and rec['all_original_job_log_sha256']=='658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab'
    assert rec['terminal_actual_sha256']=='97b8432e4bfc81e07ed1ceabbfd07ea86e20d1e2332f5de32b72459ce9141f3f'
    return out


def calc(rates,src):
    a=b=0;cover=[];r=L
    edges=sorted(set([L,F(1),F(3,2),F(2),F(5,2),F(3),R]+[v[1] for v in rates]+[v[1] for v in src]))
    for end in edges[1:]:
        while rates[a][1]<=r:a+=1
        while src[b][1]<=r:b+=1
        assert rates[a][0]<=r<end<=rates[a][1] and src[b][0]<=r<end<=src[b][1]
        cover.append((r,end,rates[a][2],src[b][2]));r=end
    assert (a,b,r)==(948,1346,R)
    ratesum=F(0);weighted=F(0);raw=F(0);ch=bytes(32);bands=[]
    def arc(q):
        return arb.pi()/2 if not q else (-4*exact(q)).exp().asin()
    limits=[L,F(1),F(3,2),F(2),F(5,2),F(3),R];acc=F(0)
    for l,r,k,g in reversed(cover):
        end=ratesum+k*(r-l)
        fee=upper(arb(2).sqrt()*(arc(ratesum)-arc(end))/(4*exact(k)))*g
        assert fee>=0
        raw+=g*(r-l);acc+=fee;weighted+=fee
        row=prim.canonical([str(l),str(r),str(k),str(g),str(fee)])
        ch=hashlib.sha256(ch+hashlib.sha256(row).digest()).digest()
        if l in limits:
            i=limits.index(l)
            bands.append(dict(interval=[str(l),str(limits[i+1])],weighted_upper=show(acc)))
            acc=F(0)
        ratesum=end
    return dict(complete=True,source_cells=len(src),positive_reference_rows=len(rates),
                exact_full_common_cells=len(cover),raw_selected_A0_L1=show(raw),
                weighted_selected_source=show(weighted),true_regular_physical_source_A0=show(F('.31')*weighted),
                exact_physical_reference_attenuation=show(upper((-4*exact(ratesum)).exp())),
                complete_row_chain_sha256=ch.hex(),intervals=list(reversed(bands)),
                original_scientific_producer_calls=0)


def main():
    assert os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['GITHUB_REPOSITORY']==prim.REPO
    ctx.prec=320
    subject=['README.md',str(TOP/'README.md'),WF,str(CT),str(TOP/'scripts'/Path(__file__).name),str(TOP/'scripts'/Path(prim.__file__).name)]
    ev=os.environ['GITHUB_SHA']
    def check():
        subprocess.run(['git','pull','--rebase','origin','main'],check=True)
        subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subject],check=True)
        h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
        print('SELECTED_CAP_SOURCE_RULE_HEAD',h,flush=True)
        return h
    check()
    result=calc(get_rates(),get_source())
    result.update(event=ev,latest_rule_checked_head=check(),source_sha256=prim.sha(Path(__file__).read_bytes()))
    digest=emit('SELECTED_CAP_END_FORCING',result)
    print('SELECTED_CAP_END_FORCING_SHA256',digest,flush=True)


if __name__=='__main__':
    main()
