"""Physical angular symbols at the two actual R607 turning circles."""
import hashlib
import json
import math
import runpy
import subprocess
import sys
from pathlib import Path

import numpy as np
from r607_explicit_two_wave_sources import digest, verified
from r607_negative_gauss_time import one
from r508_material_scalar import Scalar

ROOT=((4.671418214845624,3.0e-13),(6.230920331077978,1.9e-12))
UP=1.0000004


def polynomial(rows,i,values,h):
    n=3.*np.arange(355)
    moment=np.stack([n**j for j in range(7)])
    k=np.arange(2,7)
    c=abs(rows)
    edge=np.stack([values[i],values[i+1]])
    v=np.max(abs(edge),axis=0)+np.einsum('k,kmb->mb',2/(2*k-1),c)
    p=((abs(values[i+1]-values[i])+1e-14*abs(edge).sum(axis=0))+
       2*c.sum(axis=0))/h
    q=(2/h)**2*np.einsum('k,kmb->mb',(k-1)*k/2,c)
    return [np.max(moment@a,axis=1)*UP+1.e-130 for a in (v,p,q)]


def formatted(x):
    return format(float(x)*UP+1e-18,'.24f')


def main(data,notes):
    meta=verified(data,'meta.json','ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b')
    jets=verified(data,'jets.bin','55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5')
    obs=one(data,'short-collars.json');info=json.loads(obs.read_text())
    values=np.load(verified(data,'values.npy',info['referenceTrace']),mmap_mode='r')
    nodes=np.load(verified(data,'nodes.npy','83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'))
    pw=np.load(verified(data,'collar-powers.npy',info['files']['collar-powers.npy']))
    low=verified(data,'explicit-control-jet-rows.npz','a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd')
    with np.load(low) as f:
        grid=f['grid'];table=f['upper'][:,0,:,1]
    times=Scalar(meta,jets).times
    out=data/'symbol-output';out.mkdir(exist_ok=True)
    items=[];spaces=[]
    for side,(tau,pad) in enumerate(ROOT):
        i=np.searchsorted(nodes,tau)-1;j=np.searchsorted(grid,tau)-1;b=np.searchsorted(times,tau)-1
        h=nodes[i+1]-nodes[i]
        os=nodes[i]+h*2.**(-int(pw[i,0]));oe=nodes[i+1]-h*2.**(-int(pw[i,1]))
        rooms={}
        for key,lo,hi in [('P6 interior',os,oe),('five quintics',grid[j],grid[j+1]),('old scalar',times[b],times[b+1])]:
            room=[(tau-lo-pad-3e-14)*.99999999,(hi-tau-pad-3e-14)*.99999999]
            if min(room)<=0:raise ValueError(key+' overlaps the full physical root')
            rooms[key]=room
        hf=None
        for pth in data.rglob('summary.json'):
            f=pth.with_name('interiors.npy')
            if not f.exists():continue
            cfg=json.loads(pth.read_text());a,u=cfg['first'],cfg['end']
            if a<=i<u:
                if cfg['nodalTraceSHA']!=info['referenceTrace'] or digest(f)!=cfg['interiorSha256']:
                    raise ValueError('different physical polynomial')
                hf=polynomial(np.load(f,mmap_mode='r')[i-a],i,values,h)
        if hf is None:raise ValueError('missing root meridian')
        row=table[j]
        tensor={}
        for k,(key,initial) in enumerate([('v',row[[0,2,3,5]]),('p',row[[1,4,6]]),('q',row[[7]])]):
            raw=[float(hf[k][a])+min(float(initial[d])*138**(a-d) for d in range(min(a,len(initial)-1)+1)) for a in range(7)]
            tensor[key]=[formatted(v) for v in raw]
        # Original covariant six-slot normalization, both w>.995, |u|<.391.
        V,P,Q=(np.array(list(map(float,tensor[key]))) for key in ('v','p','q'))
        iw=1/.995;u=.391
        six=[V[0],iw*P[0],iw*V[1],iw**2*(Q[0]+u*P[0]),iw**2*(P[1]+u*V[1]),iw**2*(V[2]+u*P[0])]
        items.append(dict(rows=tensor,six=[formatted(x) for x in six]))
        spaces.append(dict(side=side,p6=int(i),low=int(j),scalar=int(b),rootClearance=rooms))
    fname=out/'explicit-root-input.json'
    fname.write_text(json.dumps(dict(eta='0.0000000000008449',items=items,spaces=spaces)))
    print('R607_PHYSICAL_GERM',json.dumps(spaces),flush=True)
    boxes=runpy.run_path(str(notes/'2026-12-07-e68bc6c3-R556-bounded-turning-data.py'))['boxes']
    (out/'slices.json').write_text(json.dumps(boxes(meta,jets)))
    subprocess.run(['node','--max-old-space-size=2900','--input-type=module','-e',OBSERVER,str(notes),str(out/'slices.json'),str(fname)],check=True)

OBSERVER = r"""
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
const notes=process.argv[1], path=notes+'/2026-12-07-e68bc6c3-R579-physical-root-symbols.mjs',url=pathToFileURL(path);
let s=readFileSync(path,'utf8');
const sha=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
if(sha!=='c1484c2f455a25dd46366874f1a4af740a67084a')throw Error('different angular kernel');
const needle="bound=additions(currentJets[s],pad,s?'.391':'.046')";
if(!s.includes(needle))throw Error('different turning data interface');
s=s.slice(0,s.indexOf('const cases=[')).replace(needle,"bound=(key,k)=>pert[s][key][k]")
 .replace(/from '(\.\/[^']+)'/g,(_,n)=>'from '+JSON.stringify(new URL(n,url).href))
 .replaceAll('import.meta.url',JSON.stringify(url.href));
s+="\nconst input=JSON.parse(readFileSync(process.argv[3],'utf8'));const pert=input.items.map(y=>Object.fromEntries(Object.entries(y.rows).map(([k,a])=>[k,a.map(x=>I(x)[1])])));";
s+="\nconst r=evaluateNonlinearTurningCoefficients(metric,base,slices,1024,2048,{eta:input.eta,jets:input.items.map(x=>x.six)});";
s+="\nconsole.log('R607_TWO_ACTUAL_SYMBOLS '+JSON.stringify(r.roots));";
await import('data:text/javascript;base64,'+Buffer.from(s).toString('base64'));
"""
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
