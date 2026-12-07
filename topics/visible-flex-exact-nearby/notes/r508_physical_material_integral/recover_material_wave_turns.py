"""Recover endpoint cubics of previously validated waves by their full SHA-256."""
import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
from pathlib import Path

def load_targets(folder,side):
    found={}
    for spec in sorted(folder.rglob('identities.json')):
        body=json.loads((spec.parent/'body.json').read_text())
        row=json.loads(spec.read_text())[0]
        if int(body['side'])!=side:continue
        if body['hash']!=row['full'] or body['steps']!=18113:
            raise ValueError('body proof and trace identity disagree')
        found[row['order']]=row
    return found

def first_hashes(data,side,orders):
    import numpy as np
    from material_mobius_wave_design import PolynomialWave,polynomial_probe
    from cap_corrected_material_traces import BoundaryRecord
    class SecondRow(Exception):pass
    class First(BoundaryRecord):
        def write(self,buf):
            super().write(buf)
            if len(self.first)==2*self.rowbytes:raise SecondRow
    ans={}
    field=PolynomialWave(data,data/'metric6.json',1536,0.)
    co=np.cos(np.arange(145)[:,None]*field.y)
    with np.load(data/'cols.npz') as cap:
        for j in orders:
            k=list(cap['orders']).index(j)
            z=np.stack([cap['boundary'][:,k]@co[:65],(2*side-1)*(cap['flux'][0,0,:,k]@co)])
            rec=First()
            try:
                polynomial_probe(field,None,side,j,268,start_panel=len(field.clock)+1,
                                 trial_dir=rec,initial_numerator=z)
            except SecondRow:
                ans[j]=hashlib.sha256(rec.first).hexdigest()
            else:raise ValueError('missing second material node')
    return ans

def read_rows(folder,side):
    import numpy as np
    specs=json.loads((folder/f'spec-{side}.json').read_text())
    out={}
    for name in ['own','opposite']:
        with np.load(folder/f'{name}-{side}.npz') as z:
            out[name]={int(j):r for j,r in zip(z['orders'],z['raw'])}
            out[name+'Times']=z['times']
    return specs,out

def recover(data,prices,known,output,side):
    import numpy as np
    try:from numpy._core._multiarray_umath import __cpu_features__ as features
    except ImportError:from numpy.core._multiarray_umath import __cpu_features__ as features
    target=load_targets(prices,side)
    if not target:raise ValueError('no actual old-wave proof')
    specs,base=read_rows(known,side)
    fixed={}
    def accept(rows,table):
        for row in rows:
            j=row['order']
            if j not in target or row['full']!=target[j]['full']:continue
            if row!=target[j]:raise ValueError('inconsistent full-hash metadata')
            for name in ['own','opposite']:
                if not np.array_equal(table[name+'Times'],base[name+'Times']):
                    raise ValueError('different turning clocks')
            fixed[j]=(row,table['own'][j],table['opposite'][j])
    accept(specs,base)
    output.mkdir(parents=True,exist_ok=True)
    flags=set(Path('/proc/cpuinfo').read_text().lower().split())
    cores=['']
    if {'avx512f','avx512cd','avx512dq','avx512bw','avx512vl'}<=flags:cores+=['SKYLAKEX']
    if {'avx2','fma'}<=flags:cores+=['HASWELL','ZEN']
    if 'avx' in flags:cores+=['SANDYBRIDGE']
    f512=[k for k,on in features.items() if on and k.startswith('AVX512')]
    f2=[k for k in ['AVX2','FMA3'] if features.get(k)]
    excludes=['']+[','.join(z) for z in [f512,f512+f2] if z]
    jobs=[]
    for ex in dict.fromkeys(excludes):
        for core in cores:
            left=sorted(set(target)-set(fixed))
            if not left:break
            env=dict(os.environ)
            if core:env['OPENBLAS_CORETYPE']=core
            if ex:env['NPY_DISABLE_CPU_FEATURES']=ex
            root=output.parent/'variant'
            root.mkdir(exist_ok=True)
            fn=root/'first.json'
            cm=[sys.executable,__file__,'first',str(data),str(fn),'--side',str(side),'--orders']
            subprocess.run(cm+list(map(str,left)),env=env,check=True)
            observed=json.loads(fn.read_text())
            hits=[j for j in left if observed[str(j)]==target[j]['first']]
            record={'blas':core or 'native','disabled':ex,'firstMatches':hits}
            if hits:
                prog=Path(__file__).parent/'cap_corrected_material_traces.py'
                subprocess.run([sys.executable,str(prog),'wave',str(data),str(data),str(root),
                                '--side',str(side),'--orders',*map(str,hits)],env=env,check=True)
                rr,tt=read_rows(root,side);accept(rr,tt)
                record['fullMatches']=[j for j in hits if j in fixed]
            jobs.append(record)
    arr=sorted(fixed)
    if arr:
        for n,name in enumerate(['own','opposite']):
            np.savez(output/f'{name}-{side}.npz',orders=arr,times=base[name+'Times'],
                     raw=np.stack([fixed[j][n+1] for j in arr]))
        (output/f'spec-{side}.json').write_text(json.dumps([fixed[j][0] for j in arr]))
    # Patch the proved body at its own true turn to the prescribed compact
    # cap data, and at the opposite true turn to the common endpoint basis.
    from r508_material_scalar import Ball
    def evaluated(raw,times,delta=None):
        v0,d0,v1,d1=[Ball(v) for v in raw]
        if delta is not None:
            v0,d0,v1,d1=[x-Ball(y) for x,y in zip([v0,d0,v1,d1],delta)]
        r=Ball(turn,3.2e-15);dt=Ball(times[1])-Ball(times[0]);t=(r-Ball(times[0]))/dt
        d=v1-v0;da=dt*d0;db=dt*d1
        return v0+t*(da+t*(3*d-2*da-db+t*(-2*d+da+db)))
    def measured(d):
        k=Ball(np.arange(269,dtype=float))
        def norms(x):
            x=Ball(x.mag());first=(x*k).sum()
            return [float(np.nextafter(v.mag(),np.inf)) for v in
                    (x.sum(),7.53*first,7.53**2*(x*k*k).sum()+24*first)]
        return norms(d.at(0))+norms(d.at(1))[:2]
    prices={}
    with np.load(data/'cols.npz') as cap:
        for name in ['own','opposite']:
            end=side if name=='own' else 1-side
            turn=[4.671418214845624,6.230920331077978][end]
            for j in arr:
                raw=fixed[j][1 if name=='own' else 2];times=base[name+'Times']
                if name=='opposite':
                    dif=evaluated(raw,times,base[name][j])
                else:
                    ix=list(cap['orders']).index(j)
                    exact=np.zeros((2,269));exact[0,:65]=cap['boundary'][:,ix]
                    exact[1,:145]=(2*side-1)*cap['flux'][0,0,:,ix]
                    dif=evaluated(raw,times)-Ball(exact)
                prices[f'{j}-{name}']=measured(dif)
    result={'side':side,'cpu':platform.machine(),'features':[k for k,on in features.items() if on],
            'target':sorted(target),'matched':arr,'missing':sorted(set(target)-set(fixed)),'variants':jobs,'patches':prices}
    (output/'recovery.json').write_text(json.dumps(result))
    print('RECOVERY',json.dumps(result),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();sub=a.add_subparsers(dest='action',required=True)
    p=sub.add_parser('first');p.add_argument('data',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--orders',nargs='+',type=int,required=True);p.add_argument('--side',type=int,required=True)
    p=sub.add_parser('recover')
    for key in ['data','prices','known','output']:p.add_argument(key,type=Path)
    p.add_argument('--side',type=int,choices=(0,1),required=True)
    v=a.parse_args()
    if v.action=='first':v.out.write_text(json.dumps(first_hashes(v.data,v.side,v.orders)))
    else:recover(v.data,v.prices,v.known,v.output,v.side)
