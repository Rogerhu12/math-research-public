"""New physical signed phase at the R590 P46 plus prescribed-rotation root."""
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
JETS = [3.672288e-10, 1.216776e-8, 2.150871e-9, 3.833449e-6, 9.742321e-7, 2.127839e-7]
ETA, KAPPA = '1.869e-12', '2.990e-11'
SOUTH, NORTH, AMPLITUDE = '2.1e-13', '3.8e-12', '2.307967047e-7'
BROAD = True

# Immutable scientific inputs; temporary collars and rows are not committed.
import hashlib
MANIFEST = {
  "2026-12-07-e68bc6c3-R549-projected-root-third.mjs": "5c352f35dfe988737dfaace351e8e709c15d4f83",
  "2026-12-07-e68bc6c3-R549-projected-finite-part.mjs": "73f1cbb219d36b6f552184e65b1f90dec0d5b9a9",
  "r508_physical_material_integral/projected_root_third.py": "d5bca3ce7d6fd7e24ed50b1e0eb57974befd6f6b",
  "r508_physical_material_integral/projected_aligned_phase.py": "b1119243ed2125dd79708f2d5e49f43d0786d833",
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json": "b844742506799542ecd964a445608022326d098d",
  "2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json": "d593df4b9ce3130ca00fc10c3c2facbc354ae243",
  "2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json": "b26531692607236a487af00c8df8553f5d5b4a28",
  "2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs": "295ef390557a4d7339524db82c93c69926b8fbc9",
  "2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs": "98a32d31ce81a3b13dcc56ca8b4f22cb11bbc71f",
  "r508_physical_material_integral/r508_material_scalar.py": "47b791f39d0330fb21dec4616d222f3241dc5cdc",
  "r508_physical_material_integral/broad_root_field.py": "38d61117ed2df67874d373d3ca2c293ac18fcb40",
  "r508_physical_material_integral/r508_material_inner.py": "b855fb86c4a47ac7f3ab846b363390db99c992df",
  "r508_physical_material_integral/broad_phase_mean.py": "e21dd12bcb06b317e73211210acf56eaa721dd58"
}
PHYSICAL_DIGESTS = {
  "meta.json": "ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b",
  "jets.bin": "55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5"
}
for relative, expected in MANIFEST.items():
    raw = (NOTES/relative).read_bytes()
    actual = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    if actual != expected:
        raise ValueError('different scientific source: '+relative)
for name, expected in PHYSICAL_DIGESTS.items():
    if hashlib.sha256((PHYSICAL/name).read_bytes()).hexdigest() != expected:
        raise ValueError('different physical scalar input: '+name)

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
        ('9*zpa+81*qp','138*zpa+19044*qp'), ('9*(zpp+qpp)','138*(zpp+qpp)'),
        ('np.sqrt(7.)*limit','np.sqrt(93.)*limit'), ('3.006e-9*bkw',KAPPA+'*bkw')])
    (support/'projected_root_third.py').write_text(third)
    thirds = json.loads(run([sys.executable,str(support/'projected_root_third.py'),str(OUT),str(PHYSICAL)]))
    limit = tuple((x['zThirdUpper']+1e-8)*(1+1e-8) for x in thirds)
    print('P46_THIRD',json.dumps(thirds),file=sys.stderr,flush=True)
    phase = adapt((NOTES/PHASE).read_text(),[('1.879e-10',ETA),
        ('2.031946e-11',SOUTH), ('3.691727e-10',NORTH), ('5.435e-7',AMPLITUDE)])
    if BROAD:
        phase = adapt(phase, [('f=1+5*sig','f=1+5*(sig+gg)'),
            ('+du*(P+vp*w)','+(du+gu)*(P+vp*w)'), ('+du*(A+va*w)','+(du+gu)*(A+va*w)')])
    (work/PHASE).write_text(phase)
    run(['node','--max-old-space-size=2300',str(work/PHASE),str(OUT)])
    alg = adapt((SUPPORT/'projected_aligned_phase.py').read_text(),[
        ('(.006914,.015769)',repr(limit)), ('9*pamax','138*pamax'),
        ('9*qmax,81*qmax','138*qmax,19044*qmax'), ('9*z3,81*z3','138*z3,19044*z3'),
        ('[2.85e-12,3.54e-11,3.07e-9,.000141,1.9391,10088.]','[0.]*6')])
    (support/'projected_aligned_phase.py').write_text(alg)
    collars = json.loads(run([sys.executable,str(support/'projected_aligned_phase.py'),str(OUT),str(PHYSICAL),'512']))
    exterior = json.loads((OUT/'exterior-result.json').read_text())
    total = (exterior['upper']+sum(x['price'] for x in collars))*(1+1e-10)+1e-12
    print(json.dumps(dict(third=thirds,collars=collars,exterior=exterior,total=total)))
