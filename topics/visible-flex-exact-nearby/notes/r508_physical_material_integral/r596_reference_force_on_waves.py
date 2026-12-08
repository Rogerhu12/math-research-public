"""Pair the complete R497 high forcing with the literal physical P6 waves."""
import hashlib
import json
import sys
from bisect import bisect_right
from pathlib import Path
import numpy as np
from material_terminal_directed_rayleigh import gl8, wave
from r508_material_scalar import Ball

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def run(folder):
    mesh=next(folder.rglob('nodes.npy'))
    vt=mesh.with_name('values.npy')
    assert sha(mesh)=='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
    assert sha(vt)=='7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'
    nodes=np.load(mesh);values=np.load(vt,mmap_mode='r')
    stream=[]
    for q in sorted(folder.rglob('force-*.json')):
        rows=json.loads(q.read_text())
        coeff=np.memmap(q.with_suffix('.bin'),dtype='<f8',mode='r')
        assert coeff.size==len(rows)*308*10
        coeff=coeff.reshape(-1,308,10)
        for k,row in enumerate(rows):stream.append((row[0],row[1],coeff[k]))
    stream.sort(key=lambda v:v[0])
    assert stream[0][0]==nodes[0] and stream[-1][1]==nodes[-1]
    assert all(a[1]==b[0] for a,b in zip(stream,stream[1:]))
    x,w=gl8();x=Ball(x.c[:,:,None],x.r[:,:,None]);w=Ball(w.c[:,:,None],w.r[:,:,None])
    center=Ball(np.zeros(8));rad=Ball(np.zeros(8))
    parts=sorted((json.loads(q.read_text())['first'],q.parent) for q in folder.rglob('summary.json') if q.with_name('interiors.npy').exists())
    j=0;end=0
    for first,d in parts:
        s=json.loads((d/'summary.json').read_text());p=d/'interiors.npy'
        assert first==end and sha(p)==s['interiorSha256']
        end=s['end'];c=np.load(p,mmap_mode='r')
        for k in range(first,end):
            l,r=nodes[k:k+2];left=l;h=Ball(r)-l
            cf=Ball(np.concatenate((values[k:k+2,47:],c[k-first,:,47:]),axis=0))
            while left<r:
                a,b,powers=stream[j];right=min(r,b);assert a<=left<right
                seg=Ball(right)-left
                def local(a,b):
                    return ((Ball(left)-a)+(Ball(right)-b)+seg*x)/(Ball(b)-a)
                v=wave(cf,cf,local(l,r),h)[0];u=local(a,b)
                f=Ball(powers[:,8,None])
                for power in range(7,-1,-1): f=f*u+powers[:,power,None]
                center=center-(f*v*w).sum(axis=0).sum(axis=0)*seg/2
                # RMS controls the true time remainder under exact positive
                # quadrature of the squared real P6 on this subinterval.
                ss=(v*v*w).sum(axis=0)/2
                rms=np.sqrt(np.maximum(ss.c+ss.r,0.))*(1+4e-15)+1e-160
                e=powers[:,9,None];assert np.all(e>=0)
                rad=rad+(Ball(rms)*e).sum(axis=0)*seg
                left=right
                if right==b:j+=1
    assert end==len(nodes)-1 and j==len(stream)
    print('R596_SIGNED_REFERENCE_FORCE',json.dumps(dict(cells=j,columns=8,center=center.c.tolist(),radius=((center.r+rad.c+rad.r)*(1+4e-15)+1e-160).tolist())))
if __name__=='__main__':run(Path(sys.argv[1]))
