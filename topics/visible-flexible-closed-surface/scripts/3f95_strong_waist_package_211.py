"""Assemble the R435 deliverable from the public consumer source and literal local fields."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

def digest(b):return hashlib.sha256(b).hexdigest()

def main():
    p=argparse.ArgumentParser()
    for k in ('previous_zip','work','meshes','source','formal','out'):p.add_argument(k,type=Path)
    o=p.parse_args()
    with ZipFile(o.previous_zip) as z:
        data={k:z.read(k) for k in z.namelist() if k.startswith('source/')}
        for label in ('direct128','waist-design'):
            n=f'positions/{label}.npz';data[n]=z.read(n)
    for name in ('3f95_strong_waist_rich_normal_contact.py','3f95_strong_waist_r410_modal_gauss_newton.py'):
        data['source/'+name]=(o.source/name).read_bytes()
    data['R435.md']=o.formal.read_bytes()
    data['positions/contact256.npz']=(o.work/'contact256/field.npz').read_bytes()
    for f in sorted(o.work.glob('contact256-*')):
        if f.is_file():data['receipts/'+f.name]=f.read_bytes()
    for f in ('contact256.log','direct128-point.json','direct128-point.log'):
        data['receipts/'+f]=(o.work/f).read_bytes()
    for f in sorted(o.meshes.iterdir()):
        if f.is_file():data['meshes/'+f.name]=f.read_bytes()
    required={'positions/direct128.npz':'257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f',
        'positions/waist-design.npz':'275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5',
        'positions/contact256.npz':'480121af50b3558c8ec1f4859a3cd09f252cf7f941366ca10d5ca2d8dccfccaf',
        'meshes/R395-waist-t000.stl':'c0d104ec4b453d3a49b595b33c785fc1e7fbadc3ad167bdb09ee33e0d22359b4',
        'meshes/R395-waist-t050.stl':'e228d8205b91bea96e1bee440275ddb577cb289923f46d50409c516a2f563e81',
        'meshes/R395-waist-t100.stl':'c1216faafec50c46154ba561a26f0b28f06bce50398fb72565d4e81221654cee',
        'receipts/contact256-whole.json':'3994178869d2dae8748b2cfec2920babc3173ca6aaeb581615c28678be482ddb',
        'receipts/contact256-geometry-4096.json':'f224338f171bf45b125e9e3faeca91a253f031d022ee18e4142e451eea353679',
        'receipts/contact256-material.json':'d0818dfb3d94c192331897f105f4604e0bcf90e239fe5c6780e9d8c576d3c72c'}
    for n,s in required.items():
        if digest(data[n])!=s:raise ValueError(('different literal field, mesh or receipt',n))
    n=json.loads(data['receipts/direct128-point.json'])['angle_nodes']
    data['REPRODUCE.md']=('''# Verify the R435 positions and complete certificates

Set `OPENBLAS_NUM_THREADS=1` and `OMP_NUM_THREADS=1` in Python 3.12 with NumPy and SciPy. The material metric, predecessor and child are literal archived arrays.
Run these commands from the extracted package.

```bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p verify
b=source/3f95_short_waist
f=positions/contact256.npz
p=positions/direct128.npz
r=positions/waist-design.npz
python "${b}_correlated_radial.py" "$p" --reference "$r" --rad 2048 --angles ANGLES --arc 65536 --receipt verify/point.json
python "${b}_adaptive_correlated_rows.py" "$f" "$r" --parent "$p" --parent-receipt verify/point.json --stop-at-lower --rad 1024 --arc 65536 --angles 768 1024 1536 2048 3072 --out verify/whole.json
prior=
for n in 1024 2048 4096; do
 path="verify/geometry-$n.json"
 python "${b}_child_full_bounds.py" "$f" --reference "$r" --rad "$n" --ang "$((n/4))" --arc 65536 --batch 8 $prior --receipt "$path"
 prior="--continue-from $path"
done
python "${b}_material_rigid_witness.py" "$f"
python "${b}_closed_meshes.py" "$f" verify/meshes --rad 14 --nu 36
python "${b}_mesh_embedding.py" verify/meshes/*.stl
```

The native contact solve uses 256 spans, 85 modes, 89 angular-sector bins and 96 signed sites. Its 12 accepted physical steps are in receipts/contact256.log. The precise arrays allow rechecking certificates independently of the hardware used for the original floating-point search.
'''.replace('ANGLES',str(n))).encode()
    data['SHA256.json']=json.dumps({k:[len(v),digest(v)] for k,v in sorted(data.items())},indent=2).encode()
    with ZipFile(o.out,'w',ZIP_DEFLATED,compresslevel=7) as z:
        for k,v in sorted(data.items()):z.writestr(k,v)
    with ZipFile(o.out) as z:
        if z.testzip() is not None:raise IOError('archive CRC')
        for k,(size,sha) in json.loads(z.read('SHA256.json')).items():
            b=z.read(k)
            if len(b)!=size or digest(b)!=sha:raise IOError(k)
    print(json.dumps(dict(path=str(o.out),bytes=o.out.stat().st_size,members=len(data),sha256=digest(o.out.read_bytes()))))

if __name__=='__main__':main()
