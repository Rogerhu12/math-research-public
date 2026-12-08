"""Fuse the pinned directed world transport with a different, correlation-preserving scalar algebra."""
from pathlib import Path
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys

old=Path('scripts','r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp').read_bytes();sha=hashlib.sha1(b'blob '+str(len(old)).encode()+b'\0'+old).hexdigest()
if sha!='6f08813736251c18467eaf7e818df85d9dfb4ce9':raise ArithmeticError('physical transport changed')
s=old.decode();parts=Path('scripts','r940_transport_first_order_interval_taylor_models_only_on_the_saved_unresolved_initial_focal_subpatches_of_the_repaired_torus.cpp').read_text()
def pick(a,b):return s[s.index(a):s.index(b)]
def trans(z):return re.sub(r'\bI\b','T',z)
vec=trans(pick('using V=','inline I readI(')).replace('a[0].m,a[1].m,a[2].m','a[0].a.m,a[1].a.m,a[2].a.m')
coords=trans(pick('inline double mid(', 'inline bool test(')).replace('.m','.a.m')
test=trans(pick('inline bool test(', 'uint64_t nodes=' )).replace('const Cell&','const ::Cell&').replace('coords(hull(m))','coords(second::hull(m))')
parts=parts.replace('@VECTOR@',vec).replace('@TRANSPORT@',trans(pick('struct G {','struct Net {'))).replace('@COORDS@',coords).replace('@TEST@',test)
from fractions import Fraction as F
from flint import ctx
import r940_certify_the_repaired_torus_initial_diameter_and_both_physical_curvature_contacts_using_its_complete_ambient_maps as prev
import numpy as np
ctx.prec=128
cert=json.loads(next(Path('full-dia').rglob('all-initial-pairs-and-two-exact-focal-contact-enclosures.json')).read_text())
if F(cert['global_world_derivative_upper'])>=F(117,100):raise ArithmeticError('global physical derivative budget')
# For Phi(x)/s every factor is I+E_i; the same coefficient kernel controls prod_i(1+||E_i||).
z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
mp=prev.Map(prev.first.driver.World(),z['controls'],z['labels'],F(0))
if not mp.s>1 or mp.coeff_bounds()[0]>F(cert['global_world_derivative_upper']):raise ArithmeticError('wrong unscaled derivative')
delta=F(17,100)
if 1-(F(7,4)/(2*F(948,1000)))**2<=(2*delta+delta*delta)**2:raise ArithmeticError('short raw chord normal threshold')
all_focal=json.loads(next(Path('proved-focal').rglob('initial-focal-interval-status.json')).read_text())
if all_focal['unresolved'] or all_focal['start']!=12*int(sys.argv[1]):raise ArithmeticError('wrong initial focal partition')
new=Path('scripts','r940_certify_the_complete_initial_reach_of_the_repaired_torus_by_excluding_every_genuine_doubly_normal_chord.cpp').read_text()
new=new.replace('@LOAD@',pick(' ifstream c("true-world-intervals.txt")',' ifstream p("raw-rational-world-net.bin"'))
s=s[:s.index('uint64_t nodes=0,')]+parts+'\n'+new
s=s.replace('#include <vector>','#include <vector>\n#include <unordered_map>')
Path('double-normal-whole.cpp').write_text(s)
subprocess.run(['g++','-std=c++17','-ffp-contract=off','-O3','-fno-fast-math','double-normal-whole.cpp','-o','whole-pairs'],check=True)
part=int(sys.argv[1]);subprocess.run(['./whole-pairs',str(12*part),str(12*part+12),'14'],check=True)
