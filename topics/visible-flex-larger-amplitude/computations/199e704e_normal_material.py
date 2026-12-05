"""Repartition the intact 3675 material and 58e metric to a complete normal descendant's exact world pieces."""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
import importlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from c9e73f4a_axial_material import AxialNative, WIDE
from c9e73f4a_global_gram_packet import iv, material, number, reference, world_grid
from c9e73f4a_normal_fit import AXIAL,CAP,METRIC,PHYSICAL,digest

v=importlib.import_module('199e704e_normal_vector')
ARC='d984cbcb973b02a0102c082aede6c586bf49bbc55fc533eef2fcbdbaaceea4a3'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('directory','partition','arc','out'):p.add_argument(key,type=Path)
    p.add_argument('--scope',type=Path,required=True);a=p.parse_args();d=a.directory
    z=SimpleNamespace(**{k:d/path for k,path in v.FILES.items()});z.cartesian=z.physical;z.state_sha=WIDE
    if any(digest(path)!=sha for path,sha in ((z.axial,AXIAL),(z.frozen,METRIC),(z.physical,PHYSICAL),
            (Path(__file__).with_name('c9e73f4a_cap_profile.json'),CAP),(a.arc,ARC))):raise ValueError('source identity')
    world=list(map(Q,json.loads(a.partition.read_text())))
    if world!=sorted(set(world)) or world[0]!=0 or world[-1]!=1:raise ValueError('invalid partition')
    with np.load(z.axial,allow_pickle=False) as state:N=AxialNative(z,state,256)
    if not set(world_grid(z,N))<=set(world):raise ValueError('missing original complete physical pieces')
    cuts=sorted(set(world+N.cuts));start=cuts.index(Q(.999));end=len(cuts)-1
    if cuts[start]>Q(999,1000):raise ArithmeticError('boundary proof omits part of its claimed closed collar')
    arc=json.loads(a.arc.read_text());A=np.array(arc['midpoint_f0_to_f5_and_cell_f6'])
    if A.shape!=(256,7,2):raise ValueError('arc table')
    _,ch,c=N.float_model
    with a.out.open('w') as f:
        f.write(f'VISIBLEGRAM1 {len(world)-1} {end} 256\n');number(f,iv(Q(ch.L)))
        for l,r in zip(world,world[1:]):number(f,iv(l));number(f,iv(r))
        for row in A:
            for l,r in row:f.write(f'{l:.17g} {r:.17g}\n')
        reference(f,ch,c)
        for l,r in zip(cuts,cuts[1:]):
            j=bisect_right(world,l)-1;w=world[j+1]-world[j]
            if not world[j]<=l<r<=world[j+1]:raise ArithmeticError('unpartitioned physical span')
            f.write(f'{j}\n')
            for x in (l,r-l,(l-world[j])/w,(r-l)/w):number(f,iv(x))
            material(f,N,l,r)
    latitude=N.fields(cuts[start],cuts[start])[0]
    boundary_hi=float(np.max(latitude.hi));boundary_lo=float(np.min(latitude.lo));material_collar=Q(999,1000)
    if Q(boundary_hi)>=material_collar:raise ArithmeticError('native boundary exceeds the advertised common material collar')
    scope=dict(start=start,end=end,left=str(cuts[start]),right='1',boundary_latitude=[boundary_lo,boundary_hi],
               all_phase_material_collar=str(material_collar),world_pieces=len(world)-1,world_partition=digest(a.partition),
               material=AXIAL,metric=METRIC,cap_metric=CAP,material_packet=digest(a.out),arc=ARC)
    a.scope.write_text(json.dumps(scope,indent=2)+'\n');v.report('repartitioned_material',**scope)


if __name__=='__main__':main()
