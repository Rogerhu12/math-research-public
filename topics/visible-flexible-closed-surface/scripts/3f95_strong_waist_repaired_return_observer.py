"""Observe all changed charts, reading only the original Hermite intervals needed for join checks."""
from contextlib import contextmanager
from hashlib import sha256
from importlib import import_module
from pathlib import Path
from unittest.mock import patch
import argparse
import json
import zipfile
import numpy as np

E=import_module('3f95_strong_waist_return_small_edge')
O=import_module('3f95_strong_waist_foot_closed_observer')


class SelectedCoefficients:
    _mmap=None

    def __init__(self,path,shape,dtype):
        nt,nr=shape[:2]
        nodes={0,nr-2}
        for t in (.011,.14,.43,.80,.968,0.,1.):
            for q in (t,1-t):
                for step in (0.,2e-6,-2e-6):
                    v=min(1.,max(0.,q+step))
                    nodes.add(min(nr-2,int(v*400)))
        keep=sorted(nodes|{i+1 for i in nodes})
        self.index={q:i for i,q in enumerate(keep)}
        self.c=np.empty((nt,len(keep),*shape[2:]),dtype=dtype)
        n=int(np.prod(shape[2:]))*dtype.itemsize
        with zipfile.ZipFile(path) as arch,arch.open('c.npy') as member:
            if np.lib.format.read_magic(member)!=(1,0):raise ValueError('wrong physical array')
            if np.lib.format.read_array_header_1_0(member)!=(shape,False,dtype):
                raise ValueError('wrong physical layout')
            for h in range(nt):
                for i in range(nr):
                    raw=member.read(n)
                    if len(raw)!=n:raise ValueError('truncated physical array')
                    if i in self.index:
                        self.c[h,self.index[i]]=np.frombuffer(raw,dtype=dtype).reshape(shape[2:])
            if member.read(1) or np.any(self.c[:,self.index[0]]):
                raise ValueError('invalid incoming rim or array end')

    def __getitem__(self,key):
        q,s=key
        if q!=slice(None) or s.step is not None or s.stop!=s.start+2:
            raise ValueError('unsupported view')
        return self.c[:,[self.index[s.start],self.index[s.start+1]]]


def run(a):
    with patch.object(E,'EndCoefficients',SelectedCoefficients):
        base=E.parent(a.field,a.exterior,a.previous)
    f=E.R.Family(base,a.repair)
    if f.kind!='outer' or base.physical!='17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472':
        raise ValueError('expected an outward displacement of the actual registered parent')
    source=O.D.C.sha(O.__file__)
    ident=[f.physical,f.original.metric_id,a.grid,source]
    old=[base.physical,*ident[1:]]
    a.output.mkdir(exist_ok=True)
    # Band.six returns its parent unchanged for j=2,3 wherever kind=outer.
    for j in (2,3):
        for n in range(a.grid[2]):
            name=f'chart-{j}-phase-{n:02d}.json'
            source_file=a.source/name
            raw=source_file.read_bytes(); rec=json.loads(raw)
            if rec['identity']!=old or rec['j']!=j or rec['phase']!=n:
                raise ValueError('changed parent observer')
            if not (a.output/name).exists():
                rec.update(identity=ident,inherited_identical_chart=old[0],source_row_sha256=sha256(raw).hexdigest())
                temp=(a.output/name).with_suffix('.part')
                temp.write_text(json.dumps(rec)); temp.replace(a.output/name)
    # Lower two family nodes are the previous two literal outward displacements.
    original=base.base.base
    O.run(f,original.wing,a.grid,a.output)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in ('field','exterior','repair','source','output'):p.add_argument(s,type=Path)
    p.add_argument('previous',type=Path,nargs=2)
    p.add_argument('--grid',type=int,nargs=3,default=[89,153,19])
    run(p.parse_args())
