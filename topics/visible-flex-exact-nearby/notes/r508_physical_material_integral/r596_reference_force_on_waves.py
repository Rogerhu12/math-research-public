"""Pair the complete R497 high forcing with the literal physical P6 waves."""
import hashlib
import json
import sys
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
    mass=np.zeros((len(stream),3,8));freq=3*np.arange(47,355)[:,None]
    def upper(z):return (z.c+z.r)*(1+4e-13)+1e-175
    def positive_sum(z,axis):
        return Ball(np.sum(z.c,axis=axis),np.sum(z.r+2e-12*np.abs(z.c),axis=axis)*(1+2e-12)+1e-175)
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
                v,dt,angle=wave(cf,cf*freq,local(l,r),h);u=local(a,b)
                f=Ball(powers[:,8,None])
                for power in range(7,-1,-1): f=f*u+powers[:,power,None]
                center=center-positive_sum(positive_sum(f*v*w,0),0)*seg/2
                for ix,der in enumerate((dt,angle,v)):
                    energy=positive_sum(positive_sum(der*der*w,0),0)*seg/4
                    mass[j,ix]+=upper(energy)
                # RMS controls the true time remainder under exact positive
                # quadrature of the squared real P6 on this subinterval.
                ss=(v*v*w).sum(axis=0)/2
                rms=np.sqrt(np.maximum(ss.c+ss.r,0.))*(1+4e-15)+1e-160
                e=powers[:,9,None];assert np.all(e>=0)
                rad=rad+(Ball(rms)*e).sum(axis=0)*seg
                left=right
                if right==b:j+=1
    assert end==len(nodes)-1 and j==len(stream)
    # Each test has 8 reference-energy scalars at either end. These are
    # genuine material traces of the literal high port.
    qtrace=Ball(values[[0,-1],47:,:]);omega=Ball.endpoints(np.nextafter(np.hypot(1,freq),-np.inf)*(1-1e-14),np.nextafter(np.hypot(1,freq),np.inf)*(1+1e-14))
    traces=np.sqrt(upper(positive_sum(qtrace*qtrace*omega/2,1)))*(1+2e-14)
    np.savez_compressed('physical-test-energy.npz',cells=np.array([(a,b) for a,b,_ in stream]),upper=mass*(1+2e-10)+1e-150,end_norm_upper=traces)
    print('R596_SIGNED_REFERENCE_FORCE',json.dumps(dict(cells=j,columns=8,center=center.c.tolist(),radius=((center.r+rad.c+rad.r)*(1+4e-15)+1e-160).tolist(),trace=traces.tolist(),l2=np.sqrt(mass[:,2].sum(axis=0)*(1+2e-10)+1e-150).tolist())))
if __name__=='__main__':run(Path(sys.argv[1]))
