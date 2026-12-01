"""Stream exactly the two physical Hermite knot rows needed by the f105 outer return."""
import argparse
from copy import copy
from hashlib import sha256
from importlib import import_module
from pathlib import Path
from resource import getrusage, RUSAGE_SELF
from unittest.mock import patch
import zipfile
import numpy as np

R=import_module('3f95_strong_waist_return_curvature_repair')
B=R.T.B
FIELD='f1058e0d5df175ffb5a9d9b5ad0d7a16873488c490c0eacf987190d40033662d'


class EndCoefficients:
    def __init__(self,field,shape,dtype):
        self.end=np.empty((shape[0],2,*shape[2:]),dtype=dtype)
        self.last=shape[1]-1
        with zipfile.ZipFile(field) as ar,ar.open('c.npy') as raw:
            if np.lib.format.read_magic(raw)!=(1,0):
                raise ValueError('unexpected npy header')
            sh,fort,dt=np.lib.format.read_array_header_1_0(raw)
            if (sh,fort,dt)!=(shape,False,dtype):
                raise ValueError('unexpected coefficient layout')
            delta=int(np.prod(shape[2:]))*dtype.itemsize
            for i in range(shape[0]):
                if np.any(np.frombuffer(raw.read(delta),dtype=dtype)):
                    raise ValueError('incoming rim is unclamped')
                skip=(shape[1]-3)*delta
                while skip:
                    buf=raw.read(min(1<<18,skip))
                    if not buf:raise ValueError('truncated coefficient archive')
                    skip-=len(buf)
                self.end[i]=np.frombuffer(raw.read(2*delta),dtype=dtype).reshape((2,*shape[2:]))
            if raw.read(1):raise ValueError('unexpected trailing coefficient')
    def __getitem__(self,key):
        if key!=(slice(None),slice(self.last-1,self.last+1)):
            raise IndexError('this exact endpoint view cannot evaluate the interior wing')
        return self.end


class Foot(B.StoredFoot):
    def __init__(self,path,cached=None):
        with path.open('rb') as stream:self.sha=B.stream_hash(stream)
        if self.sha!=FIELD:raise ValueError('unregistered complete wing')
        with np.load(path,allow_pickle=False) as m:
            self.g=str(m['g'])
            self.divisor=int(m['radial_divisor']);self.last=int(m['last'])
            self.modes=int(m['modes']);self.time_degree=int(m['time_degree'])
            if self.g!=B.F.W.TARGET or str(m['kind'])!='straight-after-3/50':
                raise ValueError('different geometry')
        self.v=B.F.W.uniform_knots(self.divisor,self.last)
        self.c=EndCoefficients(path,(self.time_degree+1,self.last+1,3,self.modes+1,3),np.dtype('<c16'))


def parent(field,exterior,previous):
    # All source hashes used by the original physical constructor stay literal.
    # Only storage access changes, and every unexpected read fails explicitly.
    with patch.object(B,'StoredFoot',Foot):
        p=B.Family(field,exterior)
    if p.physical!='2aed1dff85d9da763a44014b8fea83eb51f9a47490e83ed357c912c25713e47d':
        raise ValueError('different exterior/collar identity')
    for f in previous:
        p=R.D.Family(p,f)
    return p


def prepare_phase(family, directory, index):
    base=R.D.W.Through(family,0.)
    grid_basis=R.basis(R.breakpoints(base))
    times=np.unique(np.r_[np.linspace(0,1,13),(np.arange(5)+.37)/5])
    if not 0<=index<len(times):raise ValueError('time index')
    key=sha256((R.D.C.sha(R.__file__)+family.physical+str((6,8))+
                times.tobytes().hex()).encode()).hexdigest()[:24]
    directory.mkdir(exist_ok=True)
    arc=copy(base)
    arc.t=times[index]
    actual=arc.baseline
    def partial(rad,angles):
        rows=np.empty((6,len(rad),len(angles),3))
        for i in range(0,len(rad),3):
            for j in range(0,len(angles),24):
                rows[:,i:i+3,j:j+24]=actual(rad[i:i+3],angles[j:j+24])
        return rows
    arc.baseline=partial
    R.D.report('phase-base-ready',phase=index,rss=getrusage(RUSAGE_SELF).ru_maxrss)
    grid=R.make_grid(arc,grid_basis,8,89+(index%3)*8,.17+.22*(index%4),
                     directory/f'{key}-{index:02d}.npy')
    R.D.report('fixed-phase-cache',physical=family.physical,phase=index,rows=grid.f.size)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('field','exterior','out','folder'):p.add_argument(k,type=Path)
    p.add_argument('previous',nargs=2,type=Path)
    p.add_argument('--phase',type=int)
    o=p.parse_args()
    if o.out.exists():raise ValueError('output exists')
    R.D.report('starting-registered-parent',rss=getrusage(RUSAGE_SELF).ru_maxrss)
    f=parent(o.field,o.exterior,o.previous)
    R.D.report('registered-parent-ready',rss=getrusage(RUSAGE_SELF).ru_maxrss)
    if f.physical!='17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472':
        raise ValueError('wrong return for this continuation')
    if o.phase is not None:
        prepare_phase(f,o.folder,o.phase)
        raise SystemExit(0)
    out=R.fit(f,o.out,8,6,13,5,o.folder)
    if out is not None:R.D.report('outer-repair-terminal',physical=out.physical,parent=f.physical,archive=R.D.C.sha(o.out))
