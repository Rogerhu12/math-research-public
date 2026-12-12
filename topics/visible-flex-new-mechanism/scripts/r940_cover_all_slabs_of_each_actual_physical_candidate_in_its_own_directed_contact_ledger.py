"""Check all time slabs of one integer control net with disjoint verifier outputs for every trial."""
import os
import shutil
import tempfile
from pathlib import Path

def full_cover(cover,Y,ep,first,deadline,result,save,tag):
    root=Path.cwd()
    dest=root/'world'
    save_files=('continuous-new-full-step-slab-counts.txt','remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt')
    sources=('spline','intrinsic_path_rectangles','spatial_double_pairs','complete_static_harmonic_torus_reach','certify_dynamic_full_step')
    n=len(Y)-1
    first=[int(j) for j in first if 0<=int(j)<n]
    order=list(dict.fromkeys([*first,*range(n)]))
    if len(order)!=n or set(order)!=set(range(n)):raise ValueError('incomplete physical time ordering')
    oldout=cover.OUT
    with tempfile.TemporaryDirectory(prefix='candidate-contact-',dir=root) as tmp:
        tmp=Path(tmp);work=tmp/'world';work.mkdir()
        for s in sources:(tmp/(s+'.py')).symlink_to(root/(s+'.py'))
        (tmp/'core.hpp').symlink_to((root/'core.hpp').resolve(strict=True))
        try:
            os.chdir(tmp);cover.OUT=work
            def checkpoint():
                os.chdir(root)
                try:save()
                finally:os.chdir(tmp)
            cover.prove(Y,ep,order,deadline,result,checkpoint)
        finally:
            os.chdir(root);cover.OUT=oldout
            for nm in save_files:
                if (work/nm).exists():shutil.copyfile(work/nm,dest/(tag+'-'+nm))
    got=result.get('certified_slabs',[])
    return len(got)==n and set(got)==set(range(n)) and result.get('remaining_box_counts')==[0,0]
