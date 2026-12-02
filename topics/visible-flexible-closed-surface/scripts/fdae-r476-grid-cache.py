"""Disk-backed, resumable storage of the checked Fourier base jets and sparse radial rules."""
import ctypes
import gc
import hashlib
import json
import mmap
import os
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix


def trim():
    gc.collect()
    try:ctypes.CDLL(None).malloc_trim(0)
    except AttributeError:pass


def cold(arr):
    m=getattr(arr,'_mmap',None)
    if m is not None and hasattr(m,'madvise'):m.madvise(mmap.MADV_DONTNEED)


class Cached:
    def __init__(self,stream,ax,rel,path):
        self.stream=stream;self.ax=ax;self.rel=rel;self.s=rel.s
        self.header=json.loads((path/'meta.json').read_text());self.u=np.asarray(self.header['angles'])
        self.orig_u=self.u.copy();self.maps=tuple(np.load(path/(k+'.npy'),mmap_mode='r',allow_pickle=False) for k in ['h','z'])
        self.blocks=[];start=0
        with np.load(path/'rules.npz',allow_pickle=False) as rules:
            for i,j in enumerate(self.header['charts']):
                x=rules['x'+str(i)];end=start+len(x)
                rb=[]
                for d in (0,1,2):
                    key=str(i)+'_'+str(d)+'_'
                    rb.append(csr_matrix((rules[key+'data'],rules[key+'ix'],rules[key+'ptr']),shape=(len(x),self.s.nr)))
                self.blocks.append((j,x,rb,(self.maps[0][start:end],self.maps[1][start:end]),rules['e'+str(i)],rules['g'+str(i)]))
                start=end
        self.records=stream.Records(self)
        self.set_phase(0.);self.drop()
    def set_phase(self,t):
        self.u=self.orig_u-np.pi*t/3
        self.harm=[self.rel.phy.angular(self.u,k) for k in range(3)]
        m=self.maps[0].shape[-1];freq=np.rint(np.fft.fftfreq(m)*m).astype(int)
        self.angle=np.exp(3j*freq[:,None]*self.u);self.turn=np.exp(1j*self.u)
    def decode(self,co,idx=None,ix=None):
        return self.stream.Grid.decode(self,co,idx,ix)
    def score(self,c,pricing=False):return self.ax.A.Grid.score(self,c,pricing)
    def drop(self):
        for v in self.maps:cold(v)
        self.harm=[];self.angle=None;self.turn=None


def store(gr,path,identity):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.writing');tmp.mkdir(exist_ok=True)
    n=sum(len(x) for _,x,_,_,_,_ in gr.blocks);_,_,_,co,_,_=gr.blocks[0];shape=(n,*co[0].shape[1:])
    files=[np.lib.format.open_memmap(tmp/(k+'.npy'),mode='w+',dtype=np.complex128,shape=shape) for k in ('h','z')]
    small={};charts=[];start=0
    for i,(j,x,rb,co,E,G) in enumerate(gr.blocks):
        charts.append(j);end=start+len(x)
        for f,v in zip(files,co,strict=True):f[start:end]=v
        small['x'+str(i)]=x;small['e'+str(i)]=E;small['g'+str(i)]=G
        for d,r in enumerate(rb):
            key=str(i)+'_'+str(d)+'_';small[key+'data']=r.data;small[key+'ix']=r.indices;small[key+'ptr']=r.indptr
        start=end
    for f in files:f.flush();cold(f)
    np.savez(tmp/'rules.npz',**small)
    (tmp/'meta.json').write_text(json.dumps(dict(identity=identity,angles=gr.u.tolist(),charts=charts)))
    os.replace(tmp,path)


def grids(stream,ax,rel,w,coeff,extras,where):
    cfg=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
         (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]+list(extras)
    out=[]
    for spec in cfg:
        identity=dict(implementation=hashlib.sha256(Path(stream.__file__).read_bytes()).hexdigest(),base=rel.F.field_id,metric=rel.F.metric_id,
                      radial=rel.s.spans,modes=len(rel.s.ks),warp=hashlib.sha256(coeff.tobytes()).hexdigest(),grid=list(spec))
        sub=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()[:20];path=where/sub
        if not (path/'meta.json').exists():
            grid=stream.Grid(ax,rel,w,coeff,*spec);store(grid,path,identity)
            del grid
            rel.F.real.base.traces.cache_clear();trim()
        cached=Cached(stream,ax,rel,path)
        if cached.header['identity']!=identity:raise ValueError('foreign persistent spectral grid')
        out.append(cached)
        print(json.dumps(dict(stage='cached-grid',grid=spec,path=sub,max_rss_MiB=stream.rss())),flush=True)
    return out,cfg
