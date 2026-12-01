"""Resume uncovered cells with one authenticated read-only physical context shared by fork."""
import argparse
import ctypes
import fcntl
import hashlib
import importlib.util
import itertools
import json
import os
from pathlib import Path
import resource
import sys


def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
    p.add_argument('--workers',type=int,default=3);a=p.parse_args()
    repo,work=a.repo.resolve(),a.work.resolve()
    top=Path(__file__).parent;directory=work/'four-natural'
    sci=top/'astra-fa7bea82-waist-four-natural-negative-residual.py'
    ctxpath=top/'astra-fa7bea82-waist-four-natural-directed-context.py'
    assert hashlib.sha256(ctxpath.read_bytes()).hexdigest()=='67e48508c9e6fc70c30a653077f45185936b48f66451bfb6110854d02b104b9e'
    old=load(sci,'negative_scientific_worker')
    seen=set()
    for f in directory.glob('residual-*-*.jsonl'):
        s,t=map(int,f.stem.split('-')[1:]);n=0
        for q in f.read_bytes().splitlines(keepends=True):
            if not q.endswith(b'\n'):break
            r=json.loads(q);assert r['cell']==s+n and r['cell'] not in seen
            seen.add(r['cell']);n+=1
        assert s+n<=t
    missing=sorted(set(range(3073))-seen)
    if not missing:return
    blocks=[]
    for _,g in itertools.groupby(enumerate(missing),lambda p:p[1]-p[0]):
        order=[v for i,v in g];stop=order[-1]+1;b=order[0]
        while b<stop:
            t=min(b+16,stop)
            while (directory/f'residual-{b}-{t}.jsonl').exists() and (directory/f'residual-{b}-{t}.jsonl').stat().st_size:
                t-=1;assert t>b
            blocks.append((b,t));b=t
    libc=ctypes.CDLL(None,use_errno=True)
    libc.fallocate.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_longlong,ctypes.c_longlong]
    reserved=set()
    for s,t in blocks:
        f=directory/f'residual-{s}-{t}.jsonl'
        with f.open('a') as stream:
            assert f.stat().st_size==0
            ans=libc.fallocate(stream.fileno(),1,0,(t-s)*4096)
            if ans!=0:raise OSError(ctypes.get_errno(),'reserve physical rows')
        reserved.add(f)
    print('starting',len(seen),'complete cells;',len(blocks),'reserved blocks',flush=True)
    ctx=load(ctxpath,'shared_physical_context')
    shared=ctx.load(repo,work)
    print('shared context RSS KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    real_spec=importlib.util.spec_from_file_location;real_open=Path.open
    def use_shared(name,location,*par,**kw):
        sp=real_spec(name,location,*par,**kw)
        if name=='four_directed' and Path(location).resolve()==ctxpath.resolve():
            sp.loader.exec_module=lambda m:setattr(m,'load',lambda r,w:shared if (r,w)==(repo,work) else None)
        return sp
    def use_reserved(path,mode='r',*par,**kw):
        if mode=='x' and path in reserved:
            fp=real_open(path,'r+',*par,**kw)
            fcntl.flock(fp,fcntl.LOCK_EX|fcntl.LOCK_NB)
            assert path.stat().st_size==0
            return fp
        return real_open(path,mode,*par,**kw)
    importlib.util.spec_from_file_location=use_shared;Path.open=use_reserved
    count=min(a.workers,len(blocks));children=[]
    # Distribute short reservations by current total length.
    jobs=[[] for _ in range(count)];length=[0]*count
    for s,t in blocks:
        i=min(range(count),key=lambda j:length[j]);jobs[i].append((s,t));length[i]+=t-s
    for lane in jobs:
        pid=os.fork()
        if pid:
            children.append(pid);continue
        try:
            sys.argv=[str(sci),'--repo',str(repo),'--work',str(work)]
            for s,t in lane:sys.argv+=['--blocks',str(s),str(t)]
            old.main();print('finished scientific lane',os.getpid(),flush=True);os._exit(0)
        except BaseException:
            import traceback
            traceback.print_exc();os._exit(1)
    result=[os.waitpid(k,0) for k in children]
    print('scientific lane statuses',result,flush=True)
    if any(v for _,v in result):sys.exit(2)
if __name__=='__main__':main()
