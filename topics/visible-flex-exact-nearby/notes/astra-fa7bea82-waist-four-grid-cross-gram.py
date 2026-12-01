"""Receive signed real four-column Gram intervals while the new physical differential is present."""
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import runpy
import sys


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canonical(v):
    return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()


def gram(v,c,defect,masks,weight):
    np=c.np;den=1<<112
    result={k:[[[F(0),F(0)] for _ in range(4)] for _ in range(4)] for k in masks}
    for side,p in enumerate(defect):
        coeff=c.legendre_coefficients(p.Fourier())
        assert coeff.real.lo.shape[-1]==4
        remainder=[F(float(e)) for e in np.broadcast_to(p.error.hi,(4,))]
        for lab,mask in masks.items():
            if lab=='tent' and side==1:continue
            rr=coeff.real[mask];ii=coeff.imag[mask]
            value=[[None]*4 for _ in range(4)]
            for a in range(4):
                for b in range(a,4):
                    product=rr[:,:,a]*rr[:,:,b]+ii[:,:,a]*ii[:,:,b]
                    if lab=='tent':product=product*weight[mask][:,None]
                    radial=c.reduce_box(product,axis=0);z=c.Box(0.)
                    for k in range(radial.lo.shape[0]):z=z+radial[k]*c.box(F(1,2*k+1))
                    value[a][b]=[F(float(z.lo)),F(float(z.hi))]
            n=[v.rootup(max(F(0),value[j][j][1])) for j in range(4)]
            # Full unweighted angular l1 error also bounds every compressed or attenuated band.
            for a in range(4):
                for b in range(a,4):
                    err=remainder[a]*remainder[b]+n[a]*remainder[b]+n[b]*remainder[a]
                    z=result[lab][a][b]
                    z[0]+=value[a][b][0]-err;z[1]+=value[a][b][1]+err
    encoded={}
    for key,G in result.items():
        for a in range(4):
            for b in range(a):G[a][b]=G[b][a]
        encoded[key]=[[[int(lo*den//1),int(-((-hi*den)//1))] for lo,hi in row] for row in G]
    return encoded


def main():
    argv=sys.argv[1:]
    def arg(k):return argv[argv.index('--'+k)+1]
    s,t=int(arg('start')),int(arg('stop'))
    folder=Path(arg('work')).resolve()/'four-grid'
    p=Path(__file__).with_name('astra-fa7bea82-waist-four-grid-positive-resume.py')
    science=folder/f'continued-{s}-{t}.jsonl'
    incoming=[] if not science.is_file() else [x for x in science.read_bytes().splitlines(keepends=True) if x.endswith(b'\n')]
    cursor=s+len(incoming)
    assert int(arg('resume'))==s
    target=folder/f'source-grams-{s}-{t}.jsonl'
    old={}
    if target.is_file():
        for line in target.read_bytes().splitlines(keepends=True):
            assert line.endswith(b'\n');z=json.loads(line);assert line==canonical(z) and z['cell'] not in old
            old[z['cell']]=z
    assert set(range(s,cursor))<=set(old)
    original=importlib.util.spec_from_file_location
    def extra_spec(name,loc,*par,**kw):
        spec=original(name,loc,*par,**kw)
        if name!='four_r210':return spec
        execute=spec.loader.exec_module
        def load(module):
            execute(module);prior=module.modal_costs
            def receive(v,c,tc,g,masks,w):
                nonlocal cursor
                assert s<=cursor<t and set(masks)=={'low64','high65','mean','tent','whole'}
                if cursor not in old:
                    G=gram(v,c,g,masks,w[0])
                    row={'cell':cursor,'denominator':1<<112,'gram':G}
                    with target.open('ab') as f:f.write(canonical(row));f.flush()
                cursor+=1
                return prior(v,c,tc,g,masks,w)
            module.modal_costs=receive
        spec.loader.exec_module=load
        return spec
    importlib.util.spec_from_file_location=extra_spec;sys.argv=[str(p),*argv]
    runpy.run_path(str(p),run_name='__main__')
    assert cursor==t
    rec=canonical({'source':sha(Path(__file__).read_bytes()),'physical_source':sha(p.read_bytes()),'range':[s,t],
                   'science':sha(science.read_bytes()),'grams':sha(target.read_bytes()),'bytes':target.stat().st_size})
    target.with_suffix('.receipt.json').write_bytes(rec);print('complete signed Gram',len(rec),sha(rec),flush=True)


if __name__=='__main__':
    main()
