"""Retain the full signed nodal load at the raw Cauchy-locked center."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np


def merge(root):
    area=root
    refined=root/'low-refined'
    old_rows=[]
    for group in range(4):
        entries=np.asarray(json.loads((root/f'packed-{group}.json').read_text()))
        old_rows.extend((l,r,group) for l,r,*_ in entries)
    all_roots=[];groups=[]
    for g in range(4):
        times=[];packs=[]
        for part in range(4):
            folder=refined/f'{g}-{part}'
            paths=list(folder.rglob('packed-0.json'))
            if len(paths)!=1:raise ValueError(('refined archive',g,part))
            head=paths[0];clock=np.asarray(json.loads(head.read_text()))
            stream=head.with_suffix('.bin')
            if stream.stat().st_size!=len(clock)*25*10*8:raise ValueError("refined stream shape")
            val=np.memmap(stream,dtype='<f8',mode='r',shape=(len(clock),25,10))
            if not np.all(np.isfinite(val)) or np.min(val[:,:,9])<0:raise ValueError('refined rows')
            times.append(clock);packs.append(val)
        clock=np.concatenate(times);ix=np.argsort(clock[:,0],kind='stable')
        clock=clock[ix];val=np.concatenate(packs)[ix]
        groups.append((clock,val));all_roots.extend((l,r,g) for l,r,*_ in clock)
    old=np.array(sorted(old_rows));new=np.array(sorted(all_roots))
    for a in (old,new):
        if a[0,0]!=0 or np.any(a[1:,0]!=a[:-1,1]) or np.any(a[:,1]<=a[:,0]):
            raise ValueError("common physical time interval")
    if old[-1,1]!=new[-1,1]:raise ValueError('wrong northern endpoint')
    i=np.searchsorted(old[:,0],new[:,0],side='right')-1
    if np.any(new[:,1]>old[i,1]) or np.any(new[:,2]!=old[i,2]):raise ValueError('wrong original parent')
    digest=hashlib.sha256()
    for k,(clock,val) in enumerate(groups):
        (area/f'packed-{k}.json').write_text(json.dumps(clock.tolist(),separators=(',',':')))
        dst=area/f'packed-{k}.bin';val.tofile(dst)
        digest.update(clock.astype('<f8').tobytes());digest.update(val.astype('<f8',copy=False).tobytes())
    print('REFINED_LOW_PHYSICAL_INPUT',len(old),len(new),digest.hexdigest(),flush=True)


def run(root,case):
    if case not in (0,1,2):raise ValueError('Bernstein index')
    merge(root)
    fn=Path(__file__).resolve().parents[1]/'2026-12-08-e68bc6c3-R596-centered-meridian-posterior.py'
    data=fn.read_bytes()
    name=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    source=data.decode()
    retain="""wn,rem=measure.report()
signedGauge=np.array([y[0,0,0]-y[-1,0,0],g@y[anchor,:,0]])-expected
np.savez_compressed(area/('physical-centered-'+str(case)+'.npz'),
    grid=grid,nodal=-measure.node,nodalRounding=measure.node_error*(1+4e-11)+1e-220,
    gauge=-signedGauge,positiveValue=positive*(1+4e-11)+1e-220,positiveFlux=flux*(1+4e-11)+1e-220,
    geometrySquared=evol.sum(axis=0)*(1+4e-11)+1e-220)
print('RAW_ERROR_SLOTS',case,np.sqrt(evol.sum(axis=(0,1))).tolist(),flush=True)
"""
    if name!='cdf2924cd3e94280c0673f6a51674a56e431089c' or source.count('wn,rem=measure.report()')!=1:
        raise ValueError('changed original meridional residual')
    source=source.replace('wn,rem=measure.report()',retain)
    exec(compile(source,str(fn),'exec'),dict(__name__='__main__',__file__=str(fn)))


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]))
