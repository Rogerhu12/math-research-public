"""Continue the full relative certificate at a smaller threshold on the same world and frozen tensor."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib
import subprocess
import numpy as np
import registered_bounds as original
import finite_cov
import union_world

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    shape=p/'actual-diameter-torus-shape-registration-and-target.npz'
    union_world.dump_controls(shape)
    c=np.load(shape)['controls'][:,240:].reshape(7,8,10,2)
    a=np.zeros((7,8,10,3),dtype='<f8');a[...,:2]=c
    (o/'material-control-seven.bin').write_bytes(a.tobytes())
    target=p/'actual-single-quintic-common-metric-controls.bin'
    if hashlib.sha256(target.read_bytes()).hexdigest()!='5dee54b936db8608aa624663e18ff3db2c0817fd34dc2acb968e2b5e3cb41296':raise ValueError('different frozen tensor')
    g=np.fromfile(target,'<f8').reshape(81,73,3)
    (o/'target-control-two.bin').write_bytes(np.stack([g,g]).astype('<f8').tobytes())
    print('two exact selected phase identifiers and areas already enclosed', (p/'unalterable-physical-areas-of-two-metric-witness-phases.txt').read_text(),flush=True)
    q=original.CHECK.replace('level>=13||calls-start>=480','level>=18||calls-start>=3200')
    q=q.replace('675,700,725,750,775,800,850,900,950,990,1001,1200,1600,2400,4000,8000,16000,32000',
                '402,405,410,415,420,430,440,450,460,480,500,540,580,620,650')
    Path('tight.cpp').write_text(union_world.base_cpp()+finite_cov.SOURCE.split('void net6(')[0]+q)
    subprocess.run(['g++','-O3','-ffp-contract=off','-fno-fast-math','-std=c++17','tight.cpp','-o','tight'],check=True)
    def run(z):subprocess.run(['./tight',str(z),str(min(z+17,68)),'400'],check=True)
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,range(0,68,17)))
if __name__=='__main__':main()
