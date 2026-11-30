"""Resume the fourth physical normal assembly from the last completed radial batch.

The angular moments, signed modes, all Cartesian terms, material quadrature,
quintic basis and final true J/JT checks come from the original R262 solve.
For each active radial strip one immutable partial band and a small pointer
are retained. Setting a smaller assembly block affects only its batching.
"""
import fcntl
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import tempfile
import textwrap

import numpy as np

HERE = Path(__file__).resolve().parent
PAIRED = '079ded9adfb48f71f6f68f5f6ef267b1077aed93c1765c00a64192af70c12570'
FRONT = 'f662017ac0c17398db1dc87bc506264c32a15a1bda21efbd4c866a06e1cf703d'


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def replace(src,old,new):
    if src.count(old)!=1:
        raise ValueError('Changed original kernel: '+old[:100])
    return src.replace(old,new)


class PartialBand:
    def __init__(self,root,binding):
        self.root=root
        self.root.mkdir(exist_ok=True,parents=True)
        self.binding=binding
        self.pointer=self.root/'active.json'
        self.pending=0
        self.last=None

    def restore(self,rows,cols):
        if self.pointer.exists():
            state=json.loads(self.pointer.read_text())
            name=state['file']
            if Path(name).name!=name or not name.startswith('partial-') or not name.endswith('.npy'):
                raise ValueError('Invalid partial band file')
            self.last=self.root/name
            if state['binding']==self.binding:
                if not self.last.is_file() or sha(self.last)!=state['sha256']:
                    raise ValueError('Incomplete or changed previous partial band')
                arr=np.load(self.last,allow_pickle=False)
                if arr.shape!=(rows,cols) or arr.dtype!=np.float64 or not arr.flags.f_contiguous:
                    raise ValueError('Wrong prior raw physical band')
                left=state['next']
                if not isinstance(left,int) or left<0 or left>self.binding['rows']:
                    raise ValueError('Invalid completed source row count')
                print(json.dumps(dict(stage='resume-native-strip',start=self.binding['start'],next_radial=left)),flush=True)
                return arr,left
        return np.zeros((rows,cols),order='F'),0

    def checkpoint(self,arr,next_row,done=False):
        self.pending+=1
        if self.pending<4 and not done:
            return
        with tempfile.NamedTemporaryFile(mode='wb',dir=self.root,prefix='partial-',suffix='.npy',
                                        delete=False) as f:
            path=Path(f.name)
            np.lib.format.write_array(f,arr,allow_pickle=False)
            f.flush()
            os.fsync(f.fileno())
        row=dict(binding=self.binding,next=int(next_row),file=path.name,sha256=sha(path))
        pending=self.root/'active.pending'
        with pending.open('w') as f:
            json.dump(row,f,sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
        os.replace(pending,self.pointer)
        directory=os.open(self.root,os.O_RDONLY|os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
        if self.last is not None and self.last!=path:
            self.last.unlink(missing_ok=True)
        self.last=path
        self.pending=0
        print(json.dumps(dict(stage='checkpoint-native-strip',start=self.binding['start'],next_radial=int(next_row),
                              done=done)),flush=True)


def rewrite(src):
    src=replace(src,"np.zeros((self.half_bandwidth+1,stop-start),order='F')",
                    "partial.restore(self.half_bandwidth+1,stop-start)")
    src=replace(src,'self.normal_band=partial.restore','self.normal_band,next_row=partial.restore')
    src=replace(src,'for left in range(0,len(linear.nodes),self.block):',
                    'for left in range(next_row,len(linear.nodes),self.block):')
    # Use exactly the same contraction order as the full native angular-width
    # call. Unallocated broadcast shapes suffice to select that contraction path.
    start="                            F=self.helper.positive_exponential_moment(sector,freq,N)"
    end="                            del F"
    a,b=src.index(start),src.index(end,src.index(start))+len(end)
    original=src[a:b]
    check="Q[:,:,:,d,e]+=np.einsum('ic,sijcd,jd->sij',za,F,zb,optimize=True)"
    if check not in original or 'alias_pairs+=' not in original:
        raise ValueError('Changed physical Gram covariance')
    ind=' '*28
    new=ind+('\n'+ind).join([
        "dummy=np.broadcast_to(np.zeros((),complex),(len(B[0]),nc,nc,3,3))",
        "plan=np.einsum_path('ic,sijcd,jd->sij',za,dummy,zb,optimize=True)[0]",
        "for k0 in range(0,nc,16):",
        "    group=slice(k0,min(k0+16,nc))",
        "    F=self.helper.positive_exponential_moment(sector,freq[:,group],N)",
        "    Q[:,:,group,d,e]+=np.einsum('ic,sijcd,jd->sij',za,F,zb[group],optimize=plan)",
        "    largest_temporary=max(largest_temporary,spectrum.nbytes+Q.nbytes+F.nbytes+B.nbytes)",
        "    del F",
        "if d==e==0:",
        "    live_pair=np.any(za!=0,axis=1)[:,None]&np.any(zb!=0,axis=1)[None,:]",
        "    alias_pairs+=int(np.count_nonzero((np.abs(freq)>N//2)&live_pair))"])
    src=src[:a]+new+src[b:]
    line="            timing['radial']+=time.monotonic()-t0"
    return replace(src,line,line+"\n            partial.checkpoint(self.normal_band,left+len(B[0]))")


def install(front):
    if sha(Path(front.__file__))!=FRONT:
        raise ValueError('Different frontal factorization')
    source=textwrap.dedent(inspect.getsource(front.PhysicalStrips.__init__))
    needle='self.code=compile(source,str(module.__file__),'
    source=replace(source,needle,'self.code=compile(rewrite(source),str(module.__file__),')
    scope=dict(vars(front),rewrite=rewrite)
    exec(compile(source,front.__file__,'exec'),scope)
    front.PhysicalStrips.__init__=scope['__init__']
    version=sha(Path(__file__))

    def packed(self,start,stop):
        root=Path(os.environ['R262_FRONTAL_WORK'])/'active-physical-band'
        root.mkdir(exist_ok=True,parents=True)
        binding=dict(kernel=version,original=sha(Path(self.module.__file__)),training=self.linear.sig,
                     block=int(self.assembly_block),start=int(start),stop=int(stop),
                     rows=len(self.linear.nodes),n=self.n,nc=self.nc)
        with (root/'lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            partial=PartialBand(root,binding)
            env=dict(vars(self.module),start=start,stop=stop,partial=partial)
            exec(self.code,env)
            obj=env['CompleteGramNormalAssemblyOnly'](self.linear,1e-6,self.helper,self.assembly_block)
            partial.checkpoint(obj.normal_band,len(self.linear.nodes),done=True)
            return obj.normal_band
    front.PhysicalStrips.packed=packed
    orig=front.FrontalSolve.__init__
    def initialize(self,nc,n,packed,bands,lam,work,chunk_blocks=4):
        # Isolate new matrix grouping from any other completed interface.
        folder=work.parent/('tiled-'+version[:16]+'-'+work.name)
        orig(self,nc,n,packed,bands,lam,folder,chunk_blocks=2)
    front.FrontalSolve.__init__=initialize


def main():
    path=HERE/'3f95_r262_paired_observers.py'
    if sha(path)!=PAIRED:
        raise ValueError('Different source and observation adapter')
    spec=importlib.util.spec_from_file_location('r262_paired',path)
    paired=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(paired)
    old=paired.install
    def add_kernel(source):
        marker="    if sha(front.__file__)!=FRONTAL:raise ValueError('Changed frontal solver')"
        extra=("""
    import importlib.util
    hook_path=Path(__file__).with_name('3f95_r262_partial_normal.py')
    hook_spec=importlib.util.spec_from_file_location('r262_partial_normal',hook_path)
    hook=importlib.util.module_from_spec(hook_spec)
    hook_spec.loader.exec_module(hook)
    hook.install(front)
""")
        return replace(old(source),marker,marker+extra)
    paired.install=add_kernel
    paired.main()


if __name__=='__main__':
    main()
