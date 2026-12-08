"""Use the actual certified time-dependent maps on each slab and keep only undecided material subpatches."""
from pathlib import Path
import hashlib
import json
import gzip
import re
import subprocess
import os
import shutil
import numpy as np
import r940_certify_the_repaired_torus_initial_diameter_and_both_physical_curvature_contacts_using_its_complete_ambient_maps as domain
name='r940_enclose_the_spacetime_focal_matrices_of_the_repaired_physical_torus_with_three_correlated_variables_and_all_registered_time_coefficients'
def hashed(name,sha):
    data=Path('scripts',name).read_bytes()
    if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=sha:raise ArithmeticError(('source drift',name))
    return data.decode()
s=hashed('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp','6f08813736251c18467eaf7e818df85d9dfb4ce9')
parts=Path('scripts','r940_transport_first_order_interval_taylor_models_only_on_the_saved_unresolved_initial_focal_subpatches_of_the_repaired_torus.cpp').read_text()
def pick(a,b):return s[s.index(a):s.index(b)]
def trans(z):return re.sub(r'\bI\b','T',z)
def once(a,b):
    global parts
    if parts.count(a)!=1:raise ArithmeticError(('template source mismatch',a))
    parts=parts.replace(a,b)
once('::I a{},x{},y{};','::I a{},x{},y{},time{};')
once('r(d){} };','r(d){} T(::I p,::I b,::I c,::I t,double d):a(p),x(b),y(c),time(t),r(d){} };')
once('mag(a.y)+a.r','mag(a.y)+mag(a.time)+a.r')
once('a.y+b.y,grow','a.y+b.y,a.time+b.time,grow')
once('-a.x,-a.y,a.r','-a.x,-a.y,-a.time,a.r')
once('a.a*b.y+b.a*a.y,','a.a*b.y+b.a*a.y,a.a*b.time+b.a*a.time,')
once('-(c*c*z.y),grow','-(c*c*z.y),-(c*c*z.time),grow')
once('d*z.x,d*z.y,grow','d*z.x,d*z.y,d*z.time,grow')
once('c*z.x,c*z.y,grow','c*z.x,c*z.y,c*z.time,grow')
vec=trans(pick('using V=','inline I readI(')).replace('a[0].m,a[1].m,a[2].m','a[0].a.m,a[1].a.m,a[2].a.m')
coords=trans(pick('inline double mid(', 'inline bool test(')).replace('.m','.a.m')
test=trans(pick('inline bool test(', 'uint64_t nodes=')).replace('inline bool test(const Cell&m){J w=transport(coords(hull(m)));','inline bool test(J x){J w=transport(coords(x));')
parts=parts[:parts.index('inline V lift(')]+'}\n'
parts=parts.replace('@VECTOR@',vec).replace('@TRANSPORT@',trans(pick('struct G {','struct Net {'))).replace('@COORDS@',coords).replace('@TEST@',test)
prefix=s[:s.index('inline bool test(')];extra=Path('scripts',name+'.cpp').read_text()
Path('whole-spacetime-focal.cpp').write_text(prefix+parts+extra)
subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','whole-spacetime-focal.cpp','-o','whole-spacetime-focal'],check=True)
world=domain.first.driver.World();body=world.m.film.body
with open('rational-film-control-bank.bin','wb') as f:
    np.array([domain.first.phys.body.D,len(body.J)],dtype='<i8').tofile(f)
    for j in body.J:
        P=domain.first.phys.body.control(j)
        if P.shape!=(96,32,6,6,3) or np.max(abs(P))>=2**52:raise ArithmeticError('unregistered control layout')
        np.asarray(P,dtype='<i8').tofile(f)
prefix=Path('cert-time')
arg=[str(next(prefix.rglob('all-certified-time-coefficients.bin'))),str(next(prefix.rglob('phase-time-bounds.txt'))),os.getenv('SPATIAL_DEPTH','3')]
subprocess.run(['./whole-spacetime-focal',*arg],check=True)
with open('pending-spacetime-focal-cells.txt','rb') as f,gzip.open('pending-spacetime-focal-cells.txt.gz','wb',compresslevel=6) as g:shutil.copyfileobj(f,g)
