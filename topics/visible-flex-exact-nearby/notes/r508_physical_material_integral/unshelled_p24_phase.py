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
    roots = adapt(roots, [('1.879e-10','1.56e-12'),
        ("const d=read('07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'),z=middleDirectionalRows(d,3);",''),
        ('{groups:d.groups,rows:z.map(v=>v.map(w=>1.607*Number(w)))}',
         json.dumps(dict(groups=[4.64,6.26],rows=[JETS])))])
    (work/ROOTS).write_text(roots)
    run(['node',str(work/ROOTS),str(OUT)])
    third = adapt((SUPPORT/'projected_root_third.py').read_text(),[
        ('2.85e-12,3.54e-11,3.07e-9,.000141','0.,0.,0.,0.'),
        ('9*zpa+81*qp','72*zpa+5184*qp'), ('9*(zpp+qpp)','72*(zpp+qpp)'),
        ('np.sqrt(7.)*limit','7.*limit'), ('3.006e-9*bkw','2.48e-11*bkw')])
    (support/'projected_root_third.py').write_text(third)
    thirds = json.loads(run([sys.executable,str(support/'projected_root_third.py'),str(OUT),str(PHYSICAL)]))
    limit = tuple((x['zThirdUpper']+1e-8)*(1+1e-8) for x in thirds)
    print('P24_THIRD',json.dumps(thirds),file=sys.stderr,flush=True)
    phase = adapt((NOTES/PHASE).read_text(),[('1.879e-10','1.56e-12'),
        ('2.031946e-11','2e-13'), ('3.691727e-10','3.3e-12'), ('5.435e-7','0')])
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
