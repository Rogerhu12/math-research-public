"""Persist complete reverse-substitution blocks, preserving the original frontal arithmetic."""
import hashlib
import inspect
import json
from pathlib import Path
import sys
import textwrap
import numpy as np


def resumable(front,technical):
    original=front.FrontalSolve.solve
    source=textwrap.dedent(inspect.getsource(original))
    def change(old,new):
        nonlocal source
        if source.count(old)!=1:
            raise ValueError('Unexpected reverse-solve source')
        source=source.replace(old,new)
    def state(solver,rhash):
        field=Path(sys.argv[sys.argv.index('--out')+1]).resolve().parent
        folder=field/'technical-linear'/solver.work.name
        folder.mkdir(parents=True,exist_ok=True)
        binding=dict(front=technical['FRONTAL'],work=solver.work.name,rhs=rhash,n=int(solver.n),b=int(solver.b),
                     cuts=[int(z) for z in solver.cuts])
        return binding,folder/(rhash+'-reverse.npz')
    def restore(solver,rhash,x):
        binding,path=state(solver,rhash)
        if not path.exists():
            return len(solver.cuts)-1,np.zeros(0)
        previous,meta=technical['read'](path)
        k=meta.pop('k')
        if not 0<=k<len(solver.cuts)-1 or meta!=binding:
            raise ValueError('Different physical reverse input')
        first=solver.cuts[k]
        if previous.shape!=(solver.n-first,) or not np.all(np.isfinite(previous)):
            raise ValueError('Incomplete reverse solution')
        x[first:]=previous
        print(json.dumps(dict(stage='actual_reverse_resume',next_chunk=k,finished=len(solver.cuts)-1-k)),flush=True)
        return k,previous[:solver.b].copy()
    def save(solver,rhash,k,x):
        binding,path=state(solver,rhash)
        technical['write'](path,x[solver.cuts[k]:],dict(binding,k=k))
    change('x=np.empty(self.n);next_x=np.zeros(0)','x=np.empty(self.n);stop_chunk,next_x=restore(self,rhash,x)')
    change('reversed(range(len(self.cuts)-1))','reversed(range(stop_chunk))')
    old="        print(json.dumps(dict(stage='physical_normal_backward'"
    change(old,"        save(self,rhash,k,x)\n"+old)
    env=dict(vars(front),restore=restore,save=save)
    exec(compile(source,front.__file__,'exec'),env)
    return env['solve']


def main():
    base=Path(__file__).with_name('3f95_r262_checkpoint_physical_step.py')
    source=base.read_text()
    if hashlib.sha256(source.encode()).hexdigest()!=expected_base:
        raise ValueError('Changed checkpoint adapter')
    old='original=front.FrontalSolve.solve'
    if source.count(old)!=1:raise ValueError('Unknown complete-solve cache')
    env={'__file__':str(base),'__name__':'__main__','resumable':resumable}
    exec(compile(source.replace(old,'original=resumable(front,globals())'),str(base),'exec'),env)


expected_base='e4dec43c4ae5296d80cda0978d7d0881e3574f4fba504f3cdae427c7e0aa23e1'
if __name__=='__main__':
    main()
