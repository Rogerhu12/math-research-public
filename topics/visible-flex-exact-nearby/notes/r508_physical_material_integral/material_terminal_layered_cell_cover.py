"""Inventory and verify continuous material-jet estimates on common physical cells."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import zipfile

OLD=48166677231
RESUME=48178212446
FOUR=48209071011
WORKFLOW='exact-nearby-e68-paired-material-cells.yml'
PREFIX='paired-material-jet-prices-v1-'
GOLD={(0,0):(0,2,16239747355),(25,23):(1988,2032,16240375142),
      (39,38):(3094,3168,16239747408),(51,49):(4116,4119,16239573274)}

GOLD_HASH={16239747355:'096f94e2885ef82d72e80f6655bd47f19d6556eed5e646eb4af67efbe2d5f2a8',
           16239573274:'70cd79c761c9b8189bcad8d9f38a8cab774a358ed72300d426f0e4edb1a339a0',
           16240375142:'c354a8506df916f40c6bb520a6aec62f3f72b1ea2d3c6e6b3b69e8d9df9633d8',
           16239747408:'4b4930be21b8b6a7a5e931557391a075f7e2b7ade7795eb6c1a0aba2224284c1'}

def dump(path,data):
    path.write_text(json.dumps(data,indent=2)+'\n')

def rows(tail,key):
    endpoint=f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/{tail}"
    pages=json.loads(subprocess.check_output(['gh','api','--paginate','--slurp',
                                              endpoint+'?per_page=100']))
    return [v for page in pages for v in page[key]]

def artifacts(run):
    return {a['name']:a for a in rows(f'runs/{run}/artifacts','artifacts') if not a['expired']}

def plan(root,out):
    partition=json.loads((root/'partition.json').read_text())
    source=json.loads((root/'resume-manifest.json').read_text())['sources']
    origin={(sgn,part):rid for sgn,part,rid in source}
    if len(source)!=102 or set(origin.values())!={OLD,RESUME}:raise ValueError('segment origin')
    tables={r:artifacts(r) for r in (OLD,RESUME)}
    complete=set()
    for job in rows(f'runs/{RESUME}/jobs','jobs'):
        m=re.match(r'segments \((-?1), (\d+),',job['name'])
        if m and job['conclusion']=='success':complete.add(tuple(map(int,m.groups())))
    # Pin every already certified range to the original 2319-element cover.
    # The old four costs and the separately recorded cell 2032 stay distinct.
    cache=root.parent/'original-cover-cache';cache.mkdir(exist_ok=True,parents=True)
    cover=blob([16241525975,'sha256:b1e21fe4ccbe3791c223d99d3e43600002c03305651c4d5356e1d1ad42578980'],cache)
    with zipfile.ZipFile(cover) as z:
        old=json.loads(z.read('coverage.json'))
    fixed={part:(aid,'sha256:'+digest) for part,aid,digest in old['source']}
    known=set(old['indices'])
    if len(fixed)!=57 or len(known)!=2319 or 2032 in known:
        raise ValueError('unexpected collected first layer')
    own=int(os.environ['GITHUB_RUN_ID']);existing={}
    # Every earlier canonical archive contains a complete verified intersection.
    for run in rows(f'workflows/{WORKFLOW}/runs','workflow_runs'):
        if run['head_branch']!='main' or run['id']==own:continue
        for name,a in artifacts(run['id']).items():
            if name.startswith(PREFIX) and name[len(PREFIX):].isdigit():
                k=int(name[len(PREFIX):]);record=(a['id'],a['digest'])
                if k in fixed and record!=fixed[k]:raise ValueError('different measured intersection')
                existing.setdefault(k,record)
    result=[];cursor=0;new=[]
    for i,e in enumerate(partition):
        l,r=e['first'],e['end'];a,b=e['lowerLeaf'],e['upperLeaf']
        if l!=cursor or r<=l:raise ValueError('nonpartition')
        cursor=r
        v=dict(part=i,first=l,end=r,minus=a,plus=b)
        if (a,b) in GOLD:
            x,y,aid=GOLD[a,b]
            if set(range(x,y))!=set(range(l,r))-{2032}:raise ValueError('prior range')
            if fixed.get(i)!=(aid,'sha256:'+GOLD_HASH[aid]):raise ValueError('old four-case identity')
            v.update(prior=aid,gold=True)
        elif i in fixed or i in existing:
            aid,digest=fixed[i] if i in fixed else existing[i]
            if not digest.startswith('sha256:'):raise ValueError('missing archive digest')
            v.update(prior=aid,priorDigest=digest)
        else:
            for side,k,slot in [(-1,a,'lower'),(1,b,'upper')]:
                rid=origin[side,k];art=tables[rid].get(f'angular-prices-{side}-{k}')
                if not art or (rid==RESUME and (side,k) not in complete):continue
                v[slot]=[art['id'],art.get('digest'),rid]
            if 'lower' in v and 'upper' in v:new.append(i)
        result.append(v)
    if cursor!=4119 or len(result)!=100:raise ValueError('material cover')
    if set().union(*(set(range(v['first'],v['end']))-{2032} for v in result if v['part'] in fixed))!=known:
        raise ValueError('first-layer cell set or physical endpoints changed')
    def priority(i):
        l,r=result[i]['first'],result[i]['end']
        return next((k for k,t in enumerate((11,1216,2,4115)) if l<=t<r),4),l
    new.sort(key=priority)
    batches=[]
    for i in range(0,len(new),4):
        batch=new[i:i+4]+[-1]*3
        batches.append({f'p{k}':batch[k] for k in range(4)})
    out.mkdir(exist_ok=True,parents=True)
    dump(out/'intersections.json',result)
    with open(os.environ['GITHUB_OUTPUT'],'a') as f:
        print('matrix='+json.dumps({'include':batches or [dict.fromkeys(['p0','p1','p2','p3'],-1)]},separators=(',',':')),file=f)
        print('any='+str(bool(new)).lower(),file=f)
    print('READY_COMMON_INTERVALS',new,'ELEMENTS',sum(result[i]['end']-result[i]['first']-(result[i]['first']<=2032<result[i]['end']) for i in new),flush=True)

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def blob(record,cache):
    aid,digest=record[:2];f=cache/f'{aid}.zip'
    if f.is_file():return f
    p=f.with_suffix('.partial')
    url=f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/artifacts/{aid}/zip"
    with p.open('wb') as sink:subprocess.run(['gh','api',url],stdout=sink,check=True)
    if digest and digest!='sha256:'+sha(p):raise ValueError(('zip hash',aid))
    p.replace(f)
    return f

def unzip_member(z,name,path):
    matches=[x for x in z.namelist() if Path(x).name==name]
    if len(matches)!=1:raise ValueError(('member',name,matches))
    path.write_bytes(z.read(matches[0]))

def calculate(root,out,i):
    import numpy as np
    from material_terminal_paired_cell_complement import run
    row=json.loads((root/'map/intersections.json').read_text())[i]
    first,end=row['first'],row['end']
    out.mkdir(exist_ok=True,parents=True)
    cache=root/'zip-cache';cache.mkdir(exist_ok=True)
    for f in cache.glob('*.zip'):
        if int(f.stem) not in (row['lower'][0],row['upper'][0]):f.unlink()
    chunks=[]
    for l,r in [(first,min(end,2032)),(max(first,2033),end)]:
        if l>=r:continue
        for sign,slot,key in [(-1,'low','lower'),(1,'high','upper')]:
            d=root/slot;d.mkdir(exist_ok=True)
            for f in d.glob('graph-*.npz'):f.unlink()
            with zipfile.ZipFile(blob(row[key],cache)) as z:
                for j in range(l,r):
                    name=f'graph-{sign}-{j}.npz'
                    unzip_member(z,name,d/name)
        target=out/f'{l}-{r}'
        run(root,target)
        with np.load(target/'local-projected-source.npz',allow_pickle=False) as z:
            if not np.array_equal(z['indices'],np.arange(l,r)):raise ValueError('cell coverage')
            chunks.append(dict(first=l,end=r,path=target.name,sha=sha(target/'local-projected-source.npz')))
    dump(out/'receipt.json',dict(row=row,chunks=chunks))

def assemble(root,out):
    import numpy as np
    out.mkdir(exist_ok=True,parents=True)
    mapping=json.loads((root/'map/intersections.json').read_text())
    here=artifacts(int(os.environ['GITHUB_RUN_ID']))
    cache=root/'zip-cache';cache.mkdir(exist_ok=True)
    physical=np.full((4119,4,8),np.nan);sources=[];clock=None
    for row in mapping:
        i=row['part'];a=here.get(PREFIX+str(i));aid=row.get('prior') or (a and a['id'])
        if not aid:continue
        digest='sha256:'+GOLD_HASH[aid] if row.get('gold') else row.get('priorDigest') or (a and a.get('digest'))
        archive=blob([aid,digest],cache)
        with zipfile.ZipFile(archive) as z:
            if not row.get('gold'):
                receipt=json.loads(z.read('receipt.json'));original=receipt['row']
                if any(original[k]!=row[k] for k in ['part','first','end','minus','plus']):raise ValueError('wrong range')
            covered=[]
            for name in z.namelist():
                if Path(name).name!='local-projected-source.npz':continue
                f=cache/'current.npz';f.write_bytes(z.read(name))
                if not row.get('gold') and not any(c['path']+'/'+'local-projected-source.npz'==name and c['sha']==sha(f) for c in receipt['chunks']):raise ValueError('scientific member digest')
                with np.load(f,allow_pickle=False) as d:
                    k=d['indices'];v=d['physical'];n=d['nodes']
                    if clock is None:clock=n.copy()
                    if not np.array_equal(n,clock) or np.any(np.isfinite(physical[k])):raise ValueError('map/duplicates')
                    if v.shape!=(len(k),4,8) or not np.isfinite(v).all() or (v<0).any():raise ValueError('jet data')
                    physical[k]=v;covered.extend(k.tolist())
            expected=set(range(row['first'],row['end']))-{2032}
            if len(covered)!=len(expected) or set(covered)!=expected:raise ValueError(('missing cells',i))
            sources.append([i,aid,sha(archive)])
    valid=np.isfinite(physical[:,0,0]);indices=np.flatnonzero(valid)
    acoustic=np.array([0,1,2,4,5,6,7])
    real=physical[:,0].max(axis=1);narrow=physical[:,1,:][:,acoustic].max(axis=1)
    np.savez_compressed(out/'physical-material-jet-cover.npz',indices=indices,nodes=clock,physical=physical[valid],
                        strips=[0,.0009,.00225,.005])
    report=dict(source=sources,indices=indices.tolist(),unmeasured=np.flatnonzero(~valid).tolist(),
        separatelyVerified=[2032],realPassed=np.flatnonzero(real<.001).tolist(),
        realExceeded=np.flatnonzero(valid&(real>=.001)).tolist(),
        strip0009BelowMiddleThreshold=np.flatnonzero(narrow<.001).tolist(),
        strip0009BelowRootThreshold=np.flatnonzero(narrow<1.982e-6).tolist())
    dump(out/'coverage.json',report)
    # The root pads exceed both full plateau/shoulder widths at the R612 brackets.
    a,b=4.67141821484,6.23092033109
    middle=(clock[1:]>=a)&(clock[:-1]<=b)
    roots=((clock[1:]>=a-.000151)&(clock[:-1]<=a+.000151))|((clock[1:]>=b-.000151)&(clock[:-1]<=b+.000151))
    print('MEASURED_STRIP_0009',json.dumps(dict(
        covered=np.flatnonzero(valid&middle).size,total=np.sum(middle).item(),
        passed=int(np.sum(valid&middle&(narrow<.001))),rootCells=np.flatnonzero(roots).tolist(),
        rootSeven=[float(narrow[i]) if valid[i] else None for i in np.flatnonzero(roots)],
        maxSeven=float(narrow[valid&middle].max()) if np.any(valid&middle) else None)),flush=True)
    print('COMPLETE_ELEMENT_JETS',len(indices),'REAL',len(report['realPassed']),'PENDING',4118-len(indices),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('op',choices=['plan','calculate','assemble'])
    p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--part',type=int)
    args=p.parse_args()
    if args.op=='calculate':calculate(args.root,args.out,args.part)
    elif args.op=='assemble':assemble(args.root,args.out)
    else:plan(args.root,args.out)
