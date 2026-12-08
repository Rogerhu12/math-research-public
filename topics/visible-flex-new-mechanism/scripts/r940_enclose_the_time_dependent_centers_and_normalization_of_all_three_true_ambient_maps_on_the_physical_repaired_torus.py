"""Prepare directed temporal Taylor data from the original controls for all later spacetime focal/pair cells."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import json
import math
import os
import subprocess
import hashlib
import numpy as np
import r940_certify_the_repaired_torus_initial_diameter_and_both_physical_curvature_contacts_using_its_complete_ambient_maps as domain
import r940_bound_every_physical_phase_of_the_repaired_torus_and_the_least_continuous_similarity_that_preserves_its_two_actual_terminal_witnesses as bounds
name='r940_enclose_the_time_dependent_centers_and_normalization_of_all_three_true_ambient_maps_on_the_physical_repaired_torus'
Q=10**8

@lru_cache(maxsize=None)
def axis(x,n):
    z=x*n;i=math.floor(z);t=z-i
    return i%n,[np.array(bounds.exact_weights(t,k),dtype=float) for k in (4,5)]

def arrays(pts):
    tab=[]
    for j,k in enumerate((96,32)):
        c=[axis(v[j],k) for v in pts];tab.append((np.array([a for a,_ in c]),np.stack([v[0] for _,v in c]),np.stack([v[1] for _,v in c])))
    return tab

def freeze(m,points,tab):
    body=m.m.film.body
    with open('material-time-tangents.bin','wb') as f:
        np.array([len(points),len(body.J),Q],dtype='<i8').tofile(f)
        for x in body.J:
            P=domain.first.phys.body.control(x);sel=P[tab[0][0],tab[1][0]];den=domain.first.phys.body.D
            out=[]
            for dir in (-1,0,1):
                y=sel if dir<0 else np.diff(sel,axis=1+dir)
                scale=(1 if dir<0 else (96 if dir==0 else 32)*5)/den
                m0=int(abs(y).max());h=m0*scale
                if m0>=2**52 or h>195:raise ArithmeticError(('raw world extent',m0,h))
                # All exact Bernstein weights are in [0,1], cast-to-double absolute error <=2^-52.
                # At most 36 rounded products and 35 additions per coefficient. This bound also covers conversion of scale.
                if 1e-11*(1+h)>=.49/Q:raise ArithmeticError('quantization guard')
                val=np.einsum('pi,pijd,pj->pd',tab[0][1 if dir==0 else 2],y.astype(float),tab[1][1 if dir==1 else 2],optimize=True)*scale
                out.append(np.rint(val*Q).astype('<i8'))
            np.stack(out,axis=1).tofile(f)

def main():
    m=domain.first.driver.World();z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    coords=[(F(2*i+1,16),F(2*j+1,8)) for i in range(8) for j in range(4)]
    coords.extend((F(float(F(i+1,8))+.021),F(float(F(j,2))+.117)) for i in range(8) for j in range(2))
    coords.extend(tuple(F(float(k)) for k in p) for p in z['labels'])
    coords.extend((F(i,79)+F(1,8),F(j,43)) for i in range(79) for j in range(43))
    if len(coords)!=3475:raise ArithmeticError(('source world center count',len(coords)))
    freeze(m,coords,arrays(coords))
    v=m.m.film
    with open('original-time-coefficients.bin','wb') as f:
        for a in (v.body.parent,v.old,m.initial[:,:domain.first.film.NW],z['controls']):
            np.asarray(a.shape,dtype='<i8').tofile(f);np.asarray(a,dtype='<f8').tofile(f)
    tt=sorted(set(F(i,k-1) for k in [len(v.body.J),len(v.body.parent),len(v.old),len(m.initial),len(z['controls'])] for i in range(k)))
    part=int(os.environ['TRUE_PART'])
    ids=np.array_split(np.arange(len(tt)-1),8)[part]
    Path('phase-time-bounds.txt').write_text(''.join(f'{i} {tt[i].numerator} {tt[i].denominator} {tt[i+1].numerator} {tt[i+1].denominator}\n' for i in ids))
    old=Path('scripts','r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp').read_bytes()
    if hashlib.sha1(b'blob '+str(len(old)).encode()+b'\0'+old).hexdigest()!='6f08813736251c18467eaf7e818df85d9dfb4ce9':raise ArithmeticError('unapproved interval Gaussian implementation')
    pre=old.decode().split('using V=array<I,3>')[0]
    material=Path('scripts',name+'.cpp').read_text()
    Path('time-world.cpp').write_text(pre+material)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','time-world.cpp','-o','time-world'],check=True)
    subprocess.run(['./time-world'],check=True)
if __name__=='__main__':main()
