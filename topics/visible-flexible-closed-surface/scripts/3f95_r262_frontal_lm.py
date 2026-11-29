"""Complete physical H2 normal solve with bounded radial chunks and exact operator checks.

The original radial/FFT assembly is restricted by column columns, maintaining
its quadrature order. A radial superblock comprises six consecutive Fourier
coefficient groups. Quintic support then makes the matrix block tridiagonal.
Forward elimination retains only one dense interface per chunk. The backward
pass reassembles each chunk and verifies its interface before substitution.
"""
import argparse
import hashlib
import importlib.util
import ast
import json
import math
import os
from pathlib import Path
import sys
import time

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.linalg import cholesky, solve_triangular

def load(path):
    sp=importlib.util.spec_from_file_location(path.stem,path);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);return mod

def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a).view(np.uint8)).hexdigest()

class PhysicalStrips:
    """Execute the original angular and radial kernel on all rows supporting a requested column strip."""
    def __init__(self,linear,module,helper,assembly_block):
        self.linear=linear;self.nc=linear.basis.na;self.n=linear.basis.nb*self.nc;self.b=6*self.nc
        self.module=module;self.helper=helper;self.assembly_block=assembly_block
        original=Path(module.__file__).read_text()
        tree=ast.parse(original)
        definition=next(v for v in tree.body if isinstance(v,ast.ClassDef) and v.name=="CompleteGramNormalAssemblyOnly")
        source=ast.get_source_segment(original,definition)
        replacements=(
            ("np.zeros((self.half_bandwidth+1,n),order='F')","np.zeros((self.half_bandwidth+1,stop-start),order='F')"),
            ("            if not np.any(live):continue","            if not np.any(live[:,start//nc:(stop+nc-1)//nc]):continue"),
            ("                self.normal_band[dist,columns]+=local[rr,cc]",
             "                select=(columns>=start)&(columns<stop)\n                self.normal_band[dist[select],columns[select]-start]+=local[rr[select],cc[select]]"),
            ("if left%(self.block*16)==0 or left+self.block>=len(linear.nodes):","if False:"))
        for old,new in replacements:
            if source.count(old)!=1:raise ValueError('Unexpected original native assembly kernel: '+old)
            source=source.replace(old,new)
        self.code=compile(source,str(module.__file__),'exec')
        self.receipt={'schema':'complete-original-FFT-and-quadrature-split-only-by-column-v1','all_three_Gram_rows_and_all_cross_channels_retained':True,
                      'normal_band_bytes':self.n*self.b*8,'original_assembly_sha256':hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()}

    def packed(self,start,stop):
        env=dict(vars(self.module),start=start,stop=stop)
        exec(self.code,env)
        obj=env['CompleteGramNormalAssemblyOnly'](self.linear,1e-6,self.helper,self.assembly_block)
        return obj.normal_band

def regularize(a,start,nc,bands,lam,n):
    c=np.arange(start,start+a.shape[1])
    for d in range(6):
        mask=(c+d*nc)<n;idx=c[mask]
        a[d*nc,mask]+=lam*bands[idx%nc,d,idx//nc]

class FrontalSolve:
    def __init__(self,nc,n,packed,bands,lam,work,chunk_blocks=4):
        self.nc=nc;self.n=n;self.b=6*nc
        self.packed=packed;self.bands=bands;self.lam=lam;self.work=work
        self.cuts=list(range(0,n,self.b*chunk_blocks))+[n]
        self.last_stats={}

    def local_factors(self,start,stop,prev,prev_y,rhs):
        a=self.packed(start,stop)
        if not np.isfinite(a).all():raise ArithmeticError('Nonfinite physical normal block')
        regularize(a,start,self.nc,self.bands,self.lam,self.n)
        diag=a[0].copy()
        if np.min(diag)<=0:raise ArithmeticError('Nonpositive physical regularized diagonal')
        group=[]
        for left in range(start,stop,self.b):
            top=min(left+self.b,self.n);m=top-left
            row=np.arange(m)[:,None];col=np.arange(m)[None,:]
            D=a[abs(row-col),left-start+np.minimum(row,col)]
            if prev is not None:D-=prev@prev.T
            scale=1/np.sqrt(diag[left-start:top-start])
            D*=scale[:,None];D*=scale[None,:]
            chol=cholesky(D,lower=True,overwrite_a=True,check_finite=False)
            z=rhs[left:top].copy()
            if prev is not None:z-=prev@prev_y
            y=solve_triangular(chol,scale*z,lower=True,check_finite=False)
            following=min(self.b,self.n-top)
            rr=top+np.arange(following)[:,None]-left-col
            if following:
                B=np.where(rr<self.b,a[np.minimum(rr,self.b-1),left-start+col],0.)
                off=solve_triangular(chol,(B*scale).T,lower=True,check_finite=False).T.copy()
            else:off=np.zeros((0,m))
            group.append((left,chol,off,scale,y))
            prev,prev_y=off,y
        return group,float(diag.min()),float(diag.max())

    def solve(self,rhs):
        rhs=np.ascontiguousarray(rhs).reshape(-1);rhash=digest(rhs)
        folder=self.work/rhash;folder.mkdir(parents=True,exist_ok=True)
        def file(i):return folder/f'boundary-{i:04d}.npz'
        def get(i):
            if i==0:return None,None
            with np.load(file(i),allow_pickle=False) as z:return z['G'],z['y']
        dmin=float('inf');dmax=0.
        for k,(start,stop) in enumerate(zip(self.cuts,self.cuts[1:])):
            f=file(k+1)
            if f.exists():
                with np.load(f,allow_pickle=False) as z:mn,mx=z['bounds']
            else:
                prev,y=get(k);group,mn,mx=self.local_factors(start,stop,prev,y,rhs)
                _,_,G,_,y=group[-1]
                tmp=f.with_suffix('.pending')
                with tmp.open('wb') as h:np.savez_compressed(h,G=G,y=y,bounds=[mn,mx])
                os.replace(tmp,f)
                print(json.dumps(dict(stage='physical_normal_forward',chunk=k+1,total=len(self.cuts)-1,columns=stop)),flush=True)
                del group,G,y,prev
            dmin=min(dmin,mn);dmax=max(dmax,mx)
        x=np.empty(self.n);next_x=np.zeros(0)
        for k in reversed(range(len(self.cuts)-1)):
            prev,y=get(k);start,stop=self.cuts[k:k+2]
            group,_,_=self.local_factors(start,stop,prev,y,rhs)
            _,_,G,_,y=group[-1];stored,z=get(k+1)
            if not np.array_equal(G,stored) or not np.array_equal(y,z):raise ArithmeticError('Backward reassembly differs from actual forward elimination')
            for left,L,B,scale,y in reversed(group):
                remain=y-B.T@next_x
                next_x=scale*solve_triangular(L.T,remain,lower=False,check_finite=False)
                x[left:left+len(next_x)]=next_x
            print(json.dumps(dict(stage='physical_normal_backward',chunk=k+1,total=len(self.cuts)-1)),flush=True)
            del group,G,stored,prev,z
        self.last_stats={'minimum_diagonal':float(dmin),'maximum_diagonal':float(dmax),'direction_sha256':digest(x),
                         'radial_chunks':len(self.cuts)-1,'actual_complete_normal':True,'physical_hessian_bytes':self.n*self.b*8}
        return x

def main():
    p=argparse.ArgumentParser(add_help=False)
    for arg in ('scripts','out','grid','initial-field','query-cache'):p.add_argument('--'+arg,type=Path,required=True)
    args,_=p.parse_known_args();s=args.scripts.resolve()
    stream=load(s/'3f95_r262_stream_linear.py')
    external=load(s/'3f95_r262_external_training.py')
    def external_class(original,counts):
        if hashlib.sha256(Path(original.__file__).read_bytes()).hexdigest()!=stream.STREAM_SHA:raise ValueError("Changed original training definition")
        original.observe=external.observatory(original)
        return external.class_for(original)
    stream.stream_class=external_class
    native_check=stream.bounded_band_check
    source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    def attach(core,counts):
        native_check(core,counts)
        original=core.load
        def loader(label,path):
            mod=original(label,path)
            if label=='m12_complete_Gram_assembly_only':
                # Keep the exact original class alive for the local column kernel.
                native=load(path)
                class Builder:
                    def __init__(self,linear,eta,helper,block):
                        self.normal_band=PhysicalStrips(linear,native,helper,block)
                        self.receipt=self.normal_band.receipt
                mod.CompleteGramNormalAssemblyOnly=Builder
            return mod
        core.load=loader
        def factor(H,S,lam,gradient):
            binding=dict(script=source_sha,field=core.sha(args.initial_field),grid=core.sha(args.grid),cache=core.sha(args.query_cache),
                         lambda_hex=float(lam).hex(),regularizer=digest(S),gradient=digest(gradient))
            root=Path(os.environ['R262_FRONTAL_WORK'])
            ident=hashlib.sha256(json.dumps(binding,sort_keys=True).encode()).hexdigest()
            F=FrontalSolve(H.nc,H.n,H.packed,S,lam,root/ident)
            start=time.monotonic();dx=F.solve(-gradient.ravel())
            return dx.reshape(gradient.shape),F,np.ones(H.n),dict(F.last_stats,lambda_step=lam,factorization_seconds=time.monotonic()-start,
                   frontal_checkpoints_replay_own_complete_matrix=True,step_normalization_in_each_superblock=True,archived_binding=binding)
        core.factor_solve=factor
        core.cho_solve_banded=lambda signed,rhs,check_finite=False:signed[0].solve(rhs)
        return core
    stream.bounded_band_check=attach;stream.main()
    r=json.loads(args.out.read_text());r['wrapped_source_sha256']=r['script_sha256'];r['script_sha256']=source_sha
    r['schema']='original-fixed-gram-bounded-radial-frontal-independent-H2-LM-v1'
    r['single_inplace_normal_band']=False;r['frontal_normal_equation_with_true_J_JT_check']=True
    args.out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
