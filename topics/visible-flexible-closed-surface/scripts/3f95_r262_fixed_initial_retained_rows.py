"""Transfer retained material rays between actual stored tensors with the exact same initial surface."""
import argparse
from fractions import Fraction
import hashlib
from importlib import import_module
from pathlib import Path
import sys

import numpy as np


def read(C,gs,c,description,child_path):
    old_path,ray_path=map(Path,description[:2])
    signature=import_module('3f95_r262_positive_branch_mean').grid_signature(gs)
    with np.load(old_path,allow_pickle=False) as old, np.load(child_path,allow_pickle=False) as child:
        if set(old.files)!=set(child.files) or not np.array_equal(child['c'],c):raise ValueError('foreign child')
        for key in old.files:
            if key=='c':continue
            if old[key].shape!=child[key].shape or old[key].dtype!=child[key].dtype or old[key].tobytes()!=child[key].tobytes():
                raise ValueError('different native/metric/basis identity '+key)
        parent=old['c']
    if parent.shape!=c.shape:raise ValueError('different spaces')
    for x,y in zip(parent.reshape(len(parent),-1).T,c.reshape(len(c),-1).T,strict=True):
        if sum(((-1)**j)*(Fraction.from_float(float(a))-Fraction.from_float(float(b))) for j,(a,b) in enumerate(zip(x,y,strict=True))):
            raise ValueError('different exact initial immersion')
    with np.load(ray_path,allow_pickle=False) as z:
        if (str(z['base'])!=C.R.sha(parent) or str(z['grid_sha'])!=signature or
                C.R.sha(z['direction'])!=str(z['direction_sha'])):raise ValueError('foreign source rays')
        rows=z['retained']
    keep={}
    for ag,ah,ax,au,sign,p,q,floor in rows:
        i,h,x,u=map(int,(ag,ah,ax,au))
        if ([i,h,x,u]!=[ag,ah,ax,au] or h!=0 or not 0<=i<len(gs) or not 0<=x<len(gs[i].labels) or
                not 0<=u<len(gs[i].u) or sign not in (-1,1) or abs(np.hypot(p,q)-1)>5e-15 or
                not np.isfinite(floor) or floor<=0):raise ValueError('invalid actual retained row')
        key=(i,h,x,u,sign,p,q,floor)
        keep[key]=(i,(h,x,u),sign,np.array([p,q]),floor)
    if len(keep)!=len(rows):raise ValueError('duplicate retained rays')
    C.R.emit('same-exact-initial-immersion-inherits-physical-rays',parent=C.R.sha(parent),child=C.R.sha(c),
             signature=signature,all_initial_coefficients_equal=True,retained=len(keep),
             source_archive=hashlib.sha256(ray_path.read_bytes()).hexdigest(),new_accepted_steps_from_transfer=0)
    return keep


def main():
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    p.add_argument('--initial-ray-source',nargs=2,required=True,type=Path)
    a,rest=p.parse_known_args()
    if '--retained-step' in rest:raise ValueError('choose exactly one means of restoring the physical rays')
    warm=Path(rest[rest.index('--warm')+1])
    e=import_module('3f95_r262_corotating_registered')
    src=e.load
    def load(name):
        mod=src(name)
        if name=='3f95_r262_positive_branch_mean':
            mod.load_step=lambda C,grids,c,description:read(C,grids,c,description,warm)
        return mod
    e.load=load
    sys.argv[1:]=rest+['--retained-step',*map(str,a.initial_ray_source),'1']
    e.main()


if __name__=='__main__':main()
