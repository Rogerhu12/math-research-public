"""Positive coefficient rates at the explicit turning circles."""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from nonlinear_positive_collar import ThirdAngle,fields,mag,low,sym
from projected_root_third import T,Pair,bp
from r508_material_scalar import Scalar
from r607_explicit_turning_symbols import polynomial,ROOT,UP
from r607_explicit_two_wave_sources import digest,verified
from r607_negative_gauss_time import one

ROOT_PAD=(3e-13,1.9e-12)


def derivative_rates(af,row,scalar_cell,side,c):
    (v,p,q),(a,pa,qa),(aa,paa,_),(aaa,_,_)=fields(af,row,scalar_cell,side)
    V,P,E,S,I,HH,S3,S1,I1,H1=c
    def pair(x,e,x1):return Pair(x,T([sym(e),sym(x1)]))
    def whole(x):return x.a+x.b
    U=Pair(T(list(map(bp,row['u']))),T(list(map(bp,row['du']))))
    K=Pair(T(list(map(bp,row['k']))),T(list(map(bp,row['dk']))))
    w=bp(row['w']);dw=sym(mag(w)*row['dlogw']*(1+1e-7))
    WB=Pair(T([w,w*U.a.a[0]]),T([dw,dw*(U.a.a[0]+U.b.a[0])+w*U.b.a[0]]))
    fv=pair(v,V,P);fp=pair(p,P,S);fe=pair(a,E,I)
    fq=pair(q,S,S3);fh=pair(aa,HH,I1);fi=pair(pa,I,S1)
    ws=WB*WB
    bb=1-(fh+U*fp)/ws
    delta=(fi-U*fe)/(ws*bb)
    drift=whole(delta).a[0]
    def adv(b,original,extra):
        return Pair(T([b.a.a[0],b.a.a[1]+drift*original]),T([b.b.a[0],b.b.a[1]+drift*sym(extra)]))
    vv=adv(fv,a.a[0],E);pp=adv(fp,pa.a[0],I);ee=adv(fe,aa.a[0],HH)
    qq=adv(fq,qa.a[0],S1);hh=adv(fh,aaa.a[0],H1);ii=adv(fi,paa.a[0],I1)
    X=(qq-U*pp)/ws-1;M=(ii-U*ee)/ws;B=1-(hh+U*pp)/ws
    W=2*vv-(pp*pp+ee*ee)/ws
    lower=(low(whole(W).a[0]),low(whole(B).a[0]))
    if min(lower)<=0:raise ValueError('positive chart lost')
    D=-X*B-M*M;Pdet=pp*D/(W*B);G=-U-2*Pdet;H=-U*X/B-Pdet+pp*K/(ws*B)
    out=[]
    for A in (G+H,G-H):
        curr=whole(A)
        out.append([mag(curr.a[0]),mag(curr.a[1]+curr.a[0]*curr.a[0]),
                    mag(A.a.a[1]),mag(A.b.a[0]),mag(A.b.a[1])])
    return np.array(out)*UP+1e-145,lower


def measures(data,notes,side):
    meta=verified(data,'meta.json','ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b')
    jets=verified(data,'jets.bin','55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5')
    with np.load(verified(data,'explicit-control-jet-rows.npz','a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd')) as f:
        grid=f['grid'];table=f['upper'][:,0,:,1]
    obs=one(data,'short-collars.json');info=json.loads(obs.read_text())
    values=np.load(verified(data,'values.npy',info['referenceTrace']),mmap_mode='r')
    nodes=np.load(verified(data,'nodes.npy','83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'))
    pw=np.load(verified(data,'collar-powers.npy',info['files']['collar-powers.npy']))
    raw=np.load(verified(data,'material-jets.npy',info['files']['material-jets.npy']),mmap_mode='r')
    out=data/'positive-rates';out.mkdir(exist_ok=True)
    radial=out/'metric.json'
    subprocess.run(['node','--input-type=module','-e',METRIC,str(notes),str(meta),str(radial)],check=True)
    metric=json.loads(radial.read_text())[side];h=np.diff(nodes)
    tau,eps=ROOT[side];direction=2*side-1
    wanted=set(np.nonzero((nodes[:-1]<max(tau,tau+direction*.006)+1e-8)&(nodes[1:]>min(tau,tau+direction*.006)-1e-8))[0])
    regular={};dls=h[:,None]*np.exp2(-pw.astype(float))
    sl=nodes[:-1]+dls[:,0]+2e-14;sr=nodes[1:]-dls[:,1]-2e-14
    for pth in data.rglob('summary.json'):
        f=pth.with_name('interiors.npy')
        if not f.exists():continue
        cfg=json.loads(pth.read_text());first,last=cfg['first'],cfg['end']
        touch=[i for i in wanted if first<=i<last]
        if not touch:continue
        if cfg['nodalTraceSHA']!=info['referenceTrace'] or digest(f)!=cfg['interiorSha256']:raise ValueError('bad meridian')
        z=np.load(f,mmap_mode='r')
        for i in touch:
            b=z[i-first];v,p,q=polynomial(b,i,values,h[i])
            k=np.arange(2,7);d=(k-1)*k*(k+1)*(k-2)/8.
            q3=(2/h[i])**3*np.max(np.einsum('k,kmb->b',d,abs(b)))*UP+1e-125
            regular[i]=np.array([v[0],p[0],v[1],q[0],p[1],v[2],q3,q[1],p[2],v[3]])
    if set(regular)!=wanted:raise ValueError('incomplete meridian')
    af=ThirdAngle(Scalar(meta,jets),1024)
    old=np.array([row['time'][0] for row in metric]+[metric[-1]['time'][1]])
    cut=[tau-i*ROOT_PAD[side] for i in (-1,1)]
    cut.extend(tau+direction*x for x in (.001,.003,.006))
    xt=np.unique(np.r_[old,grid,nodes,sl,sr,cut]);xt=xt[(xt>=old[0])&(xt<=old[-1])]
    entries=[]
    for l,r in zip(xt[:-1],xt[1:]):
        i=np.searchsorted(nodes,l,'right')-1;j=np.searchsorted(grid,l,'right')-1
        k=np.searchsorted(old,l,'right')-1
        if i not in wanted or r>nodes[i+1] or r>grid[j+1] or r>old[k+1]:raise ValueError('uncovered time')
        t=table[j];lo=np.array([t[0],t[1],t[2],t[7],t[4],t[3],18*t[7]/(grid[j+1]-grid[j]),138*t[7],t[6],t[5]])
        isshort=(l<sl[i]) or (r>sr[i])
        if isshort:
            x=raw[i,0,0].max(axis=-1);a100=raw[i,2,0].max(axis=-1)
            s=np.array([*x,32*x[3]/min(dls[i]),min(1062*x[3],72*a100[3]),
                        min(1062*x[4],72*a100[4]),min(1062*x[5],72*a100[5])])*UP+1e-121
        else:s=regular[i]
        rr={**metric[k],'time':[float(l),float(r)]}
        ic=np.searchsorted(af.Z.times,l,'right')-1
        y,lower=derivative_rates(af,rr,ic,side,(lo+s)*UP+1e-120)
        near,far=sorted((direction*(l-tau),direction*(r-tau)))
        entries.append((near,far,isshort,y,lower))
    entries.sort(key=lambda x:x[0])
    result=[]
    for rad in (.001,.003,.006):
        actual=[v for v in entries if v[0]<=rad+eps+1e-14 and v[1]>=-eps-1e-14]
        head=[v[3][:,3] for v in actual if v[0]<=eps+1e-14 and v[1]>=-eps-1e-14]
        if not head:raise ValueError('root omitted')
        delta0=np.max(head,axis=0);cumulative=np.zeros(2);base_max=np.zeros(2);total=np.zeros(2)
        for near,far,short,q,lower in actual:
            cumulative=np.maximum(cumulative,q[:,4]);base_max=np.maximum(base_max,q[:,2])
            away=near-eps-1e-14
            cheap=np.minimum(cumulative,(delta0+q[:,3])/away) if away>0 else cumulative
            total=np.maximum(total,base_max+cheap)
        bound=np.max([v[3] for v in actual],axis=0);rate=bound[:,0]
        R=total+rate**2*np.exp(rate*rad)
        last=dict(distance=rad,cells=len(actual),narrow=int(sum(v[2] for v in actual)),rate=rate.tolist(),
           unrestricted_second=bound[:,1].tolist(),twiceTaylor=(R*UP+1e-12).tolist(),
           minWb=np.min([v[4] for v in actual],axis=0).tolist(),atRoot=delta0.tolist())
        result.append(last)
        print('R607_POSITIVE_RATE',side,json.dumps(last),flush=True)
    (out/('actual-collar-%d.json'%side)).write_text(json.dumps(result))

METRIC = r"""
import fs from 'node:fs';import {pathToFileURL} from 'node:url';import {createHash} from 'node:crypto';
const [notes,meta,out]=process.argv.slice(1);
const url=pathToFileURL(notes+'/2026-12-07-e68bc6c3-R556-positive-collar-metric.mjs');
let src=fs.readFileSync(url,'utf8');
const id=createHash('sha1').update('blob '+Buffer.byteLength(src)+'\0').update(src).digest('hex');if(id!=='71cb961cbf7972b2c195a2cc1f4b58a05d871d36')throw Error('different physical metric');
src=src.slice(0,src.indexOf('if(process.argv[1]?.endsWith')).replace("I('.0000000001335')","I('.0000000000008449')")
 .replace('dlogw:1.649e-10','dlogw:1.044e-12')
 .replace(/from '(\.\/[^']+)'/g,(_,n)=>'from '+JSON.stringify(new URL(n,url).href));
const fn=await import('data:text/javascript;base64,'+Buffer.from(src).toString('base64'));
const read=n=>JSON.parse(fs.readFileSync(notes+'/'+n));
fs.writeFileSync(out,JSON.stringify(fn.priceCollarMetric(read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),JSON.parse(fs.readFileSync(meta)).times)));
"""
if __name__=='__main__':measures(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
