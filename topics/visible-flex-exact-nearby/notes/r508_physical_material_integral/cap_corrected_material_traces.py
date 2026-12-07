"""Transport the two compact polar flux centers and retain both endpoint cubics."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from material_mobius_wave_design import PolynomialWave, polynomial_probe

class BoundaryRecord:
    def __init__(self, path=None):
        self.path=path
        self.rowbytes=8*(1+4*269)
        self.first=bytearray()
        self.last=bytearray()
        self.digest=hashlib.sha256()
        self.stream=None
    def mkdir(self, **unused):
        if self.path is not None:self.path.mkdir(parents=True,exist_ok=True)
    def __truediv__(self,filename):
        if self.path is not None:self.stream=(self.path/filename).open('wb')
        return self
    def open(self,mode):
        if mode!='wb':raise ValueError(mode)
        return self
    def write(self,data):
        self.digest.update(data)
        self.first.extend(data[:max(0,2*self.rowbytes-len(self.first))])
        self.last.extend(data)
        if len(self.last)>2*self.rowbytes:del self.last[:-2*self.rowbytes]
        if self.stream is not None:self.stream.write(data)
    def close(self):
        if self.stream is not None:self.stream.close()

def layout(block, reverse):
    b=np.frombuffer(block,dtype='<f8').reshape(2,1+4*269)
    if reverse:b=b[::-1]
    return b[:,1:].reshape(4,2,269).copy(),b[:,0].copy()

def waves(data,cap,output,side,keep,orders=(10,13)):
    source=cap/'cols.npz'
    expected=['fc9ddf424ac3595ae5c288961a04537752f5db7fdaf7b96d0d54acb736e71010',
              '4b4547da8772837d676b114546c3fb1c408cbdcb020e851c0ba4967e0f182a7b'][side]
    with source.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=expected:raise ValueError('wrong R547 compact polar basis')
    z=np.load(source);field=PolynomialWave(data,data/'metric6.json',1536,0.)
    output.mkdir(parents=True,exist_ok=True)
    modes=np.arange(145)[:,None];co=np.cos(modes*field.y)
    orders=list(orders);by_end={'own':[],'opposite':[]};times={}
    specs=[]
    for j in orders:
        k=list(z['orders']).index(j)
        h=z['boundary'][:,k]@co[:65]
        p=(2*side-1)*(z['flux'][0,0,:,k]@co)
        rec=BoundaryRecord(output if keep else None)
        r=polynomial_probe(field,None,side,j,268,start_panel=len(field.clock)+1,trial_dir=rec,
                           initial_numerator=np.stack([h,p]))
        for name,block,reverse in [('own',rec.first,False),('opposite',rec.last,True)]:
            a,t=layout(block,reverse)
            if name in times and not np.array_equal(t,times[name]):raise ValueError('different endpoint clocks')
            times[name]=t;by_end[name].append(a)
        specs.append(dict(order=j,source=expected,steps=r['steps'],full=rec.digest.hexdigest(),
                          first=hashlib.sha256(rec.first).hexdigest(),last=hashlib.sha256(rec.last).hexdigest()))
    for name in by_end:
        np.savez(output/f'{name}-{side}.npz',orders=orders,times=times[name],raw=np.stack(by_end[name]))
    (output/f'spec-{side}.json').write_text(json.dumps(specs,indent=2)+'\n')
    return specs

def mix(cap,new,out):
    old=np.load(cap);fresh=np.load(new)
    if not np.array_equal(old['grid'],fresh['grid']):raise ValueError('different compact grids')
    side=int(old['side'])
    if side!=int(fresh['side']):raise ValueError('opposite geometry')
    take=[list(old['orders']).index(j) for j in [10,13]]
    if list(fresh['orders'])!=[10,13]:raise ValueError('unexpected arrived labels')
    outcols={k:np.concatenate([old[k][...,take],fresh[k]],axis=-1) for k in ('boundary','u','flux')}
    np.savez(out,**outcols,grid=old['grid'],side=side,orders=[10,13,110,113])
    return {'side':side,'own':[10,13],'opposite':[110,113]}

if __name__=='__main__':
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='action',required=True)
    w=sub.add_parser('wave');w.add_argument('data',type=Path);w.add_argument('cap',type=Path)
    w.add_argument('out',type=Path);w.add_argument('--side',required=True,type=int,choices=[0,1]);w.add_argument('--keep-waves',action='store_true')
    w.add_argument('--orders',type=int,nargs='+',default=[10,13])
    m=sub.add_parser('mix');m.add_argument('cap',type=Path);m.add_argument('new',type=Path);m.add_argument('out',type=Path)
    a=p.parse_args();result=waves(a.data,a.cap,a.out,a.side,a.keep_waves,a.orders) if a.action=='wave' else mix(a.cap,a.new,a.out)
    print(json.dumps(result),flush=True)
