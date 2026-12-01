"""Receive the whole negative continuation of the four actual natural root columns."""
import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path

import flint
import numpy as np


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canon(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()


def A(z):
    q=F(z)
    return flint.arb(q.numerator)/q.denominator


def up(z):
    k=int((z*(1<<90)).upper().ceil().unique_fmpz())
    return F(k,1<<90)


def receive(folder,only_full):
    data={};files={}
    baseline=(folder/'reset-fragments.json').read_bytes()
    assert len(baseline)==1380 and sha(baseline)=='0d3ee2e99bd003522389deb0cb6c6f34590abd41afd906d5db058fbfb023319a'
    historical=json.loads(baseline)
    for f in sorted(folder.glob('residual-*-*.jsonl')):
        raw=f.read_bytes();lines=raw.splitlines(keepends=True)
        s,t=map(int,f.stem.split('-')[1:])
        if lines and not lines[-1].endswith(b'\n'):
            lines.pop()
        assert len(lines)<=t-s
        for i,line in enumerate(lines,s):
            row=json.loads(line);assert row['cell']==i and canon(row)==line and i not in data
            data[i]=row
        files[f.name]=[len(raw),sha(raw),len(lines),sha(b''.join(lines))]
    assert all(files[k]==v for k,v in historical.items())
    return data,files


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--short-columns',type=Path,required=True)
    p.add_argument('--partial',action='store_true')
    args=p.parse_args();folder=args.work/'four-natural';flint.ctx.prec=192
    trialraw=(folder/'trial-receipt.json').read_bytes()
    assert len(trialraw)==548 and sha(trialraw)=='0033ea4a810d863bc587ac5aedaf037edc19fa565c8f8ca06847f13e981d4aa1'
    rec=json.loads(trialraw);trial=np.load(folder/'trial.npy',allow_pickle=False,mmap_mode='r')
    assert trial.shape==(3074,385,4) and trial.dtype==np.dtype('<f8')
    assert sha((folder/'trial.npy').read_bytes())==rec['trial_sha256'] and sha(trial[0].tobytes())==rec['initial']
    assert np.array_equal(trial[0],trial[1]) and sha(trial[-1].tobytes())==rec['waist']
    short=args.short_columns.read_bytes();assert (len(short),sha(short))==(38888,'ce370aa1edaaf3381e349593468a15191fa0c1f827e4d7fca1b21d6e87bfcb28')
    raw=gzip.decompress(short);assert (len(raw),sha(raw))==(152505,'1d4736460191915e20dc6f4b9ce9699f86e9b4b8082a697a54fa8e17fc9ee9e2')
    start=json.loads(raw)['columns'];assert set(start)==set(map(str,range(97,101)))
    chraw=(folder/'chart.json').read_bytes()
    assert len(chraw)==2199 and sha(chraw)=='f1b5dcc5d85a41fd6c336eb8c92b1ac80284dd2dd2afe09604e24f3772ee8a24'
    chart=json.loads(chraw);assert sha((folder/'centered-low.bin').read_bytes())==chart['low_bin']
    assert sha(Path(__file__).with_name('astra-fa7bea82-waist-four-natural-negative-residual.py').read_bytes())=='33ed5ae25cde4c0ea99d528871991d086072a76632af4c1a04b6f4015d7f3d62'
    data,files=receive(folder,not args.partial)
    if not args.partial:assert set(data)==set(range(3073))
    lo0=F(1191984371497,5000000000000);hi0=F(2383968743003,10**13);cut=hi0-F(1,200)
    ns=[F(0)]*4;ss=[F(0)]*4;sh=[F(0)]*4;sm=[F(0)]*4;near=0
    for i,row in sorted(data.items()):
        lo,hi=map(F,row['r']);assert 0<=lo<hi<=hi0
        assert sha(trial[i].tobytes())==row['right_sha'] and sha(trial[i+1].tobytes())==row['left_sha']
        if i==0:assert (lo,hi)==(lo0,hi0)
        if i==3072:assert lo==0
        if i-1 in data:assert F(data[i-1]['r'][0])==hi
        assert row['root_window']==(lo>=cut) and (lo>=cut or hi<=cut)
        z={k:list(map(F,u)) for k,u in row['source'].items()}
        assert all(len(v)==4 and min(v)>=0 for v in z.values())
        if row['root_window']:
            assert set(z)=={'mixed'};near+=1
            for j in range(4):ns[j]+=(hi-lo)*z['mixed'][j]
        else:
            assert set(z)=={'whole','primitive','mean'}
            for j in range(4):
                g,v,m=[(hi-lo)*z[k][j] for k in ('whole','primitive','mean')]
                a=min(F('3.24')*F('1.03')*(F('1.461990')*v+F('.275255')*m),F('2.055')*g)
                ss[j]+=a;sh[j]+=min(a,F('8.22')*g/388)
                sm[j]+=F('.73524954')*F('3.24')*F('1.03')*(F('1.055655')*v+F('1.163902')*m)
    results=[];physical={k:[] for k in ('signed_raw_error','signed_left_high','signed_each_mean','signed_complete_raw')}
    for j in range(97,101):
        k=j-97;col=start[str(j)];assert col['independent_even_mean']==0
        rad2=[A(0),A(0),A(0)]
        for l in range(1,97):
            for key,off in [('odd',0),('even',193)]:
                a=list(map(F,col[key][str(l)]));b=list(map(F,col[key][str(-l)]))
                lo,hi=(a[2]-b[3],a[3]-b[2]) if key=='odd' else (-a[1]-b[1],-a[0]-b[0])
                x=F(float(trial[0,off+l-1,k]));r=max(abs(x-lo),abs(x-hi));assert lo<=hi
                if key=='odd':
                    z=A(r*r)*(1+A(16*l*l))**(-A(2)/3);rad2[0]+=z;rad2[2]+=z/(5 if l>=12 else 1)
                else:rad2[1]+=A(r*r)/(1+16*l*l)
        g=(1+A(16*j*j))**(A(2)/3)
        root=((rad2[0]+rad2[1]).sqrt());hr=A('.571')*(A('9.446614')*rad2[2].sqrt()+A('7.83')*rad2[1].sqrt())
        # The R230 signed improvement is used only on its own true WPL measurement.
        rawfactor=A('7.83')/A('.73524916');convert=A('.73524954')/A('.983').sqrt()
        er=g*(rawfactor*(root+A(ns[k]))+A(ss[k]))
        mh=g*(A('8.120197')*(root+A(ns[k]))+A(sm[k]))
        ec=A(chart['per_column'][k]['b_high'])+g*(hr+convert*(rawfactor*A(ns[k])+A(ss[k])))
        cert={'root_mixed':root*g,'root_projected':hr*g,'near_mixed':A(ns[k])*g,'strict_raw':A(ss[k])*g,
              'strict_raw_high':A(sh[k])*g,'strict_each_mean':A(sm[k])*g,
              'full_signed_raw_error':er,'full_signed_raw':A(chart['per_column'][k]['raw'])+er,
              'full_signed_left_high':ec,'full_signed_mean':mh+A(chart['per_column'][k]['each_mean'])}
        for key,val in zip(physical,('full_signed_raw_error','full_signed_left_high','full_signed_mean','full_signed_raw')):
            physical[key].append(cert[val])
        results.append({a:str(up(x)) for a,x in cert.items()})
        print(j,[(a,float(up(x))) for a,x in cert.items()],flush=True)
    norm={a:str(up(sum(x*x for x in vv).sqrt())) for a,vv in physical.items()}
    print('covered',len(data),'near',near,'four-input upper',norm,flush=True)
    if args.partial:return
    out=canon({'source':sha(Path(__file__).read_bytes()),'proposal':sha(trialraw),'short_columns':sha(short),
               'chart':sha(chraw),'streams':files,'near':near,'strict':3073-near,'individual':results,'four_input':norm})
    (folder/'full-negative.json').write_bytes(out);print(len(out),sha(out),flush=True)


if __name__=='__main__':
    main()
