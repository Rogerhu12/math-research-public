"""Checkpoint complete native radial training and observing batches in the given physical chart."""
import hashlib
import json
import os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.linalg import cholesky_banded
from scipy.sparse import vstack

def digest(a):return hashlib.sha256(np.ascontiguousarray(a).view(np.uint8)).hexdigest()
def ident(basis,nodes,weights,background,coeff,N,block):
    params=dict(source=background.src.source_identity,mode=digest(basis.modes),knots=digest(basis.knots),nodes=digest(nodes),
                weights=digest(weights),field=digest(coeff),angles=int(N),batch=block,code=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    return hashlib.sha256(json.dumps(params,sort_keys=True).encode()).hexdigest()
def save(path,**data):
    tmp=path.with_suffix('.pending')
    with tmp.open('wb') as f:np.savez_compressed(f,**data)
    os.replace(tmp,path)

class BatchColumn:
    def __init__(self,parent,name):self.parent=parent;self.name=name
    def __getitem__(self,key):
        r,*rest=key if isinstance(key,tuple) else (key,)
        first,stop,step=r.indices(len(self.parent.nodes))
        if step!=1 or stop<=first:raise ValueError('Unexpected physical radial range')
        a=[]
        for j in range(first//self.parent.block,(stop-1)//self.parent.block+1):
            x=self.parent.get(j)[self.name];start=j*self.parent.block
            a.append(x[max(first-start,0):min(stop-start,len(x))])
        v=a[0] if len(a)==1 else np.concatenate(a,axis=0)
        return v[(slice(None),*rest)]

def class_for(stream):
    class Stored:
        def __init__(self,basis,nodes,weights,background,coeff,N,block=24):
            self.basis,self.nodes,self.weights,self.N,self.block=basis,nodes,weights,N,block
            self.sig=ident(basis,nodes,weights,background,coeff,N,block)
            self.dir=Path(os.environ['R262_FRONTAL_WORK'])/('native-'+self.sig)
            self.dir.mkdir(parents=True,exist_ok=True)
            self.which=None;self.record={};self.hashes={};self.statistics=None
            # Each fixed radial row of these three native spline evaluations is independent.
            batches=[basis.matrices(nodes[sl]) for sl in stream.chunks(len(nodes),block)]
            self.B0,self.B1,self.B2=[vstack(v,format='csr') for v in zip(*batches)];del batches
            self.residual=np.lib.format.open_memmap(self.dir/'physical-residual.npy',mode='w+',dtype='<f8',shape=(len(nodes),N,3))
            for j,sl in enumerate(stream.chunks(len(nodes),block)):
                path=self.dir/f'batch-{j:04d}.npz'
                if not path.exists():
                    packet,bb=background(nodes[sl],N)
                    packet+=stream.packet(basis,(self.B0[sl],self.B1[sl],self.B2[sl]),coeff,N)
                    arrays={'Xs':packet[:,1].copy(),'Xt':packet[:,2].copy(),'bb':bb,'weight':np.sqrt(weights[sl,None]*bb/N)}
                    stat=stream.bvp.statistics(packet,bb,weights[sl])
                    save(path,**arrays,stat=json.dumps(stat),binding=self.sig,index=j)
                with np.load(path,allow_pickle=False) as f:
                    if str(f['binding'])!=self.sig or int(f['index'])!=j:raise ValueError('Wrong physical native batch')
                    stat=json.loads(str(f['stat']))
                    arrays={k:f[k] for k in ('Xs','Xt','bb','weight')}
                self.hashes[j]=tuple(digest(v) for v in arrays.values())
                self.residual[sl]=stream.bvp.gram(arrays['Xs'],arrays['Xt'],arrays['bb'])*arrays['weight'][:,:,None]
                self.statistics=stream.merge_statistics(self.statistics,stat,sl.start)
                if j%12==0:print(json.dumps(dict(stage='physical_native_batch',rows=sl.stop,total=len(nodes),batch=j)),flush=True)
            self.residual.flush()
            self.Xs,self.Xt,self.bb,self.weight=[BatchColumn(self,k) for k in ('Xs','Xt','bb','weight')]
            mass=self.B0.T@self.B0.multiply(weights[:,None]);stiff=self.B1.T@self.B1.multiply(weights[:,None])
            self.bandwidth=5;self.factors={}
            if mass.nnz and max(abs(mass.tocoo().row-mass.tocoo().col))>5:raise ArithmeticError('Unexpected physical radial support')
            mb=np.array([np.pad(mass.diagonal(-d),(0,d)) for d in range(6)])
            sb=np.array([np.pad(stiff.diagonal(-d),(0,d)) for d in range(6)])
            for k in np.unique(abs(basis.modes)):
                l=cholesky_banded(sb+(float(k*k)+.01)*mb,lower=True,check_finite=False);u=np.zeros_like(l)
                for d in range(6):u[5-d,d:]=l[d,:basis.nb-d]
                self.factors[int(k)]=(l,u)
            self.shape=(len(nodes)*N*3,basis.nb*basis.na)
        def get(self,j):
            if self.which!=j:
                with np.load(self.dir/f'batch-{j:04d}.npz',allow_pickle=False) as f:
                    v={k:f[k] for k in ('Xs','Xt','bb','weight')}
                if tuple(digest(a) for a in v.values())!=self.hashes[j]:raise ValueError('An immutable physical batch changed')
                self.record=v;self.which=j
            return self.record
    return Stored

def observatory(stream):
    def wrapped(basis,nodes,weights,background,coeff,N,block=24):
        sig=ident(basis,nodes,weights,background,coeff,N,block)
        d=Path(os.environ['R262_FRONTAL_WORK'])/('observe-'+sig);d.mkdir(exist_ok=True,parents=True)
        total=None
        for j,sl in enumerate(stream.chunks(len(nodes),block)):
            p=d/f'row-{j:04d}.json'
            if p.exists():
                r=json.loads(p.read_text())
                if r['binding']!=sig or r['j']!=j:raise ValueError('Wrong observer row')
                stat=r['stat']
            else:
                data,bb=background(nodes[sl],N);data+=stream.packet(basis,basis.matrices(nodes[sl]),coeff,N)
                stat=stream.bvp.statistics(data,bb,weights[sl]);tmp=p.with_suffix('.pending')
                tmp.write_text(json.dumps(dict(binding=sig,j=j,stat=stat),allow_nan=False)+'\n');os.replace(tmp,p)
            total=stream.merge_statistics(total,stat,sl.start)
        return total
    return wrapped
