"""Force an interruption after one real reverse block and compare bitwise."""
from pathlib import Path
import importlib.util
import sys
import tempfile
import numpy as np

def module(name):
    p=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m

def run():
    front=module('3f95_r262_frontal_lm')
    cp=module('3f95_r262_checkpoint_physical_step')
    resume=module('3f95_r262_checkpoint_backward')
    rng=np.random.default_rng(281)
    n=169;nc=2;b=6*nc
    band=np.zeros((b,n));band[0]=5+rng.random(n)
    for j in range(1,b):band[j,:n-j]=rng.normal(0,.025,n-j)
    penalty=np.zeros((nc,6,1+n//nc))
    rhs=rng.normal(size=n)
    with tempfile.TemporaryDirectory() as d:
        folder=Path(d);sys.argv+=['--out',str(folder/'result.json')]
        def solver(label):
            def packed(start,stop):
                return band[:,start:stop].copy()
            return front.FrontalSolve(nc,n,packed,penalty,1e-13,folder/label,2)
        reference=solver('original').solve(rhs)
        counter=[0]
        def interrupted(path,x,metadata):
            cp.write(path,x,metadata)
            counter[0]+=1
            if counter[0]==2:raise InterruptedError
        technical=dict(vars(cp))
        technical['write']=interrupted
        partial=resume.resumable(front,technical)
        try:partial(solver('new'),rhs)
        except InterruptedError:pass
        else:raise RuntimeError('Interruption did not execute')
        complete=resume.resumable(front,vars(cp))(solver('new'),rhs)
        if not np.array_equal(reference,complete):raise ArithmeticError('Changed reverse-substitution result')
        replay=resume.resumable(front,vars(cp))(solver('new'),rhs)
        if not np.array_equal(reference,replay):raise ArithmeticError('Completed checkpoint changed solution')
        print('FULL REVERSE REPLAY',front.digest(replay),'columns',n,'partial_blocks',counter[0])
if __name__=='__main__':run()
