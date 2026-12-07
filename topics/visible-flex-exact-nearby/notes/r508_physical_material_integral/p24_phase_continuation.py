"""Use the two moving material roots of the actual unshelled R577 P24 solution."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

PHYSICAL = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
SUPPORT = Path(__file__).resolve().parent
NOTES = SUPPORT.parent
PREFIX = '2026-12-07-e68bc6c3-R549-projected-'
ROOTS, PHASE = PREFIX+'root-third.mjs', PREFIX+'finite-part.mjs'
JETS = [2.185e-10, 6.070e-9, 9.359e-10, 9.709e-7, 2.388e-7, 4.896e-8]

LOCKED = len(sys.argv)>3 and sys.argv[3]=='--locked'
BROAD = LOCKED or (len(sys.argv)>3 and sys.argv[3]=='--broad')
if BROAD:
    JETS = [9.010e-10, 2.393e-8, 3.862e-9, 3.660e-6, 9.266e-7, 2.020e-7]
if LOCKED:
    JETS = [3.266e-10, 8.844e-9, 1.400e-9, 1.37955e-6, 3.42514e-7, 7.3185e-8]
ETA = '2.82e-12' if LOCKED else ('6.88e-12' if BROAD else '1.56e-12')
KAPPA = '4.51e-11' if LOCKED else ('1.11e-10' if BROAD else '2.48e-11')
SOUTH = '3.3e-13' if LOCKED else ('8e-13' if BROAD else '2e-13')
NORTH = '5.7e-12' if LOCKED else ('1.4e-11' if BROAD else '3.3e-12')
AMPLITUDE = '2.483e-7' if LOCKED else ('1e-6' if BROAD else '0')

def adapt(src, rules):
    for old, new in rules:
        if old not in src:
            raise ValueError('kernel interface changed: '+old)
        src = src.replace(old, new)
    return src

def run(args):
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', ANGLE_CELLS='512')
    return subprocess.run(args, env=env, check=True, stdout=subprocess.PIPE, text=True).stdout

with tempfile.TemporaryDirectory() as temp:
    work = Path(temp)
    support = work/'support'
    support.mkdir()
    for f in NOTES.iterdir():
        if f.is_file() and f.name not in (ROOTS, PHASE):
            (work/f.name).symlink_to(f)
    for f in SUPPORT.glob('*.py'):
        if f.name not in ('projected_root_third.py','projected_aligned_phase.py'):
            (support/f.name).symlink_to(f)
    roots = (NOTES/ROOTS).read_text()
    roots = adapt(roots, [('1.879e-10',ETA),
        ("const d=read('07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'),z=middleDirectionalRows(d,3);",''),
        ('{groups:d.groups,rows:z.map(v=>v.map(w=>1.607*Number(w)))}',
         json.dumps(dict(groups=[4.64,6.26],rows=[JETS])))])
    (work/ROOTS).write_text(roots)
    run(['node',str(work/ROOTS),str(OUT)])
    third = adapt((SUPPORT/'projected_root_third.py').read_text(),[
        ('2.85e-12,3.54e-11,3.07e-9,.000141','0.,0.,0.,0.'),
        ('9*zpa+81*qp','72*zpa+5184*qp'), ('9*(zpp+qpp)','72*(zpp+qpp)'),
        ('np.sqrt(7.)*limit','7.*limit'), ('3.006e-9*bkw',KAPPA+'*bkw')])
    (support/'projected_root_third.py').write_text(third)
    thirds = json.loads(run([sys.executable,str(support/'projected_root_third.py'),str(OUT),str(PHYSICAL)]))
    limit = tuple((x['zThirdUpper']+1e-8)*(1+1e-8) for x in thirds)
    print('P24_THIRD',json.dumps(thirds),file=sys.stderr,flush=True)
    phase = adapt((NOTES/PHASE).read_text(),[('1.879e-10',ETA),
        ('2.031946e-11',SOUTH), ('3.691727e-10',NORTH), ('5.435e-7',AMPLITUDE)])
    if BROAD:
        phase = adapt(phase, [('f=1+5*sig','f=1+5*(sig+gg)'),
            ('+du*(P+vp*w)','+(du+gu)*(P+vp*w)'), ('+du*(A+va*w)','+(du+gu)*(A+va*w)')])
    (work/PHASE).write_text(phase)
    run(['node','--max-old-space-size=2300',str(work/PHASE),str(OUT)])
    alg = adapt((SUPPORT/'projected_aligned_phase.py').read_text(),[
        ('(.006914,.015769)',repr(limit)), ('9*pamax','72*pamax'),
        ('9*qmax,81*qmax','72*qmax,5184*qmax'), ('9*z3,81*z3','72*z3,5184*z3'),
        ('[2.85e-12,3.54e-11,3.07e-9,.000141,1.9391,10088.]','[0.]*6')])
    (support/'projected_aligned_phase.py').write_text(alg)
    collars = json.loads(run([sys.executable,str(support/'projected_aligned_phase.py'),str(OUT),str(PHYSICAL),'512']))
    exterior = json.loads((OUT/'exterior-result.json').read_text())
    total = (exterior['upper']+sum(x['price'] for x in collars))*(1+1e-10)+1e-12
    print(json.dumps(dict(third=thirds,collars=collars,exterior=exterior,total=total)))
