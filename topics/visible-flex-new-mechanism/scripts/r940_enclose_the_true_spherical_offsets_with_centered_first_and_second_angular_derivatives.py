"""Retest inherited, unresolved physical cells with centered second derivatives."""
from pathlib import Path
import json
import os
import subprocess
import sys
import numpy as np

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());source=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True);obj=out.parent/'centered_rays'
    cpp=Path(__file__).with_suffix('.cpp')
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','-fopenmp',str(cpp),'-o',str(obj)],check=True)
    old=np.load(next(source.rglob('endpoint-0-initial-directed-spatial-cover.npz')))['remaining']
    if old.shape!=(98304,4) or np.any(old[:,1]!=7):raise ArithmeticError('unexpected previous continuous cover')
    # Partition the actual remaining cells among the 6 cube faces. The separate outputs
    # retain absolute coordinates and record which condition remains uncertain.
    coeff=next(source.rglob('endpoint-0-exported-intervals.txt'))
    for face in cfg['faces']:
        cells=old[old[:,0]==face]
        if len(np.unique(cells,axis=0))!=16384:raise ArithmeticError('incomplete cube face')
        addr=out.parent/'selected-addresses.txt';np.savetxt(addr,cells,fmt='%d')
        target=out/f'face-{face}-remaining.txt'
        run=subprocess.run([str(obj.resolve()),str(coeff),str(addr),str(target),str(cfg['depth'])],
                   env={**os.environ,'OMP_NUM_THREADS':str(cfg['threads'])},stdout=subprocess.PIPE,text=True)
        print('TRUE FOUR-STAGE FACE',face,run.stdout,flush=True)
        if run.returncode==3:
            (out/f'face-{face}-strict-counterexample.txt').write_text(run.stdout)
            continue
        if run.returncode:raise RuntimeError(('failed physical interval evaluator',run.returncode))
        rows=np.loadtxt(target,ndmin=2,dtype=np.int32) if target.stat().st_size else np.zeros((0,5),np.int32)
        np.savez_compressed(out/f'face-{face}-centered-signed-offset-cover.npz',remaining=rows,statistics=run.stdout,radius=0.713)
        target.unlink()
if __name__=='__main__':main()
