"""Package the R436 literal compatible position, verification source, meshes and receipts."""
import argparse
import hashlib
import json
from importlib.machinery import SourceFileLoader
from pathlib import Path
import runpy
from zipfile import ZIP_DEFLATED,ZipFile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p=argparse.ArgumentParser()
    for key in ('work','meshes','report','formal','out'):p.add_argument(key,type=Path)
    o=p.parse_args()
    info=json.loads(o.report.read_text())
    root=Path(__file__).resolve().parent
    data={}
    coefficient=info['identity']['correction']
    second=coefficient.startswith('d586761a')
    row='rot-material256' if second else 'rot-material128'
    src=set()
    get=SourceFileLoader.get_code
    def record(loader,name):
        path=Path(loader.path).resolve()
        if path.parent==root:src.add(path)
        return get(loader,name)
    SourceFileLoader.get_code=record
    try:
        for suffix in ('revolution_extrema','revolution_tube','revolution_gram','revolution_sector_gram',
                       'revolution_tube_tiles','revolution_certificate','revolution_meshes','revolution_family','revolution_material',
                       'material_tangent_contacts'):
            path=root/('3f95_strong_waist_rich_'+suffix+'.py')
            src.add(path);runpy.run_path(str(path))
    finally:SourceFileLoader.get_code=get
    for path in sorted(src):data['source/'+path.name]=path.read_bytes()
    data['R436.md']=o.formal.read_bytes()
    for name,srcpath in [('native','direct128'),('metric','physical/waist-design'),('field',row)]:
        data['positions/'+name+'.npz']=(o.work/srcpath/'field.npz').read_bytes()
    if second:data['positions/previous.npz']=(o.work/'rot-material128/field.npz').read_bytes()
    for name,expected in info['sources'].items():
        if name=='mesh':
            path=o.meshes/'mesh-check.json'
        else:
            paths=[f for f in o.work.glob('rot-*.json') if digest(f.read_bytes())==expected]
            if not paths:raise ValueError(('missing receipt',name,expected))
            path=paths[0]
        b=path.read_bytes()
        if digest(b)!=expected:raise ValueError(('data identity',path))
        data['receipts/'+name+'.json']=b
    data['receipts/report.json']=o.report.read_bytes()
    data['receipts/discriminant.json']=(o.work/'rot-discriminant-physical.json').read_bytes()
    for mesh in json.loads(data['receipts/mesh.json'])['meshes']:
        b=(o.meshes/mesh['file']).read_bytes()
        if digest(b)!=mesh['sha256'] or len(b)>=5000000:raise ValueError(mesh['file'])
        data['meshes/'+mesh['file']]=b
    data['meshes/mesh-check.json']=data['receipts/mesh.json']
    if digest(data['positions/field.npz'])!=info['identity']['archive']:raise ValueError('field archive')
    gr=json.loads(data['receipts/gram.json'])
    if digest(data['positions/native.npz'])!=gr['parent'] or digest(data['positions/metric.npz'])!=gr['reference_archive']:
        raise ValueError('physical parent or material metric')
    prev_cmd='python "$s/revolution_gram.py" "$p" "$g" verify/previous.json --rad 128 --angles 512 --goal .0005'
    sector='sector_nodes' in gr['history'][0]
    if second:
        prev_cmd='python "$s/revolution_sector_gram.py" "$p" "$g" positions/previous.npz verify/previous.json --arc 8192 --rad 512 --goal .000064'
    # Both programs share the prefix placed in $b. Use the exact successful geometry grid.
    verify=['set -eu','export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1','mkdir -p verify',
            'b=source/3f95_strong_waist_rich_revolution','p=positions/native.npz','g=positions/metric.npz','f=positions/field.npz',
            'python "${b}_extrema.py" "$g" --cap 1379227385882213/2814749767106560 --grid 256 --arc 32768',
            prev_cmd.replace('$s/revolution_','${b}_')]
    if sector:verify.append('python "${b}_sector_gram.py" "$p" "$g" "$f" verify/gram.json --rad '+str(gr['rad'])+
                            ' --arc '+str(gr['arc'])+' --goal '+str(gr['goal'])+' --angles '+' '.join(map(str,gr['angles'])))
    else:verify.append('python "${b}_gram.py" "$p" "$g" verify/gram.json --field "$f" --rad 384 --goal .00024 --angles 512 768 1024 1536')
    angles=[r['angles'] for r in json.loads(data['receipts/tube.json'])['history']]
    tube=json.loads(data['receipts/tube.json'])
    if 'precursor' in tube:
        path=o.work/(row+'-tube-checkpoint.json')
        if digest(path.read_bytes())!=tube['precursor']:raise ValueError('precursor identity')
        data['receipts/tube-precursor.json']=path.read_bytes()
        idx=next(i for i,r in enumerate(tube['history']) if 'tile' in r)
        verify+=['python "${b}_tube.py" "$p" "$g" "$f" verify/preliminary.json --checkpoint verify/checkpoint.json --arc '+str(tube['arc'])+' --rad '+str(tube['rad'])+' --angles '+' '.join(map(str,angles[:idx])),
                 'python "${b}_tube_tiles.py" "$p" "$g" "$f" verify/checkpoint.json verify/tube.json --tile '+str(tube['history'][idx]['tile'])+' --angles '+' '.join(map(str,angles[idx:]))]
    else:verify+=['python "${b}_tube.py" "$p" "$g" "$f" verify/tube.json --rad 384 --angles '+' '.join(map(str,angles))]
    verify+=[
             'python "${b}_meshes.py" "$p" "$g" "$f" verify/meshes',
             'python "${b}_certificate.py" "$p" "$g" "$f" verify/previous.json verify/gram.json verify/tube.json verify/meshes/mesh-check.json verify/report.json']
    data['REPRODUCE.md']=('# Verify the R436 field\n\nUse Python 3.12, NumPy and SciPy. Run from the extracted directory. Each decimal STL also has its original vertex-level verification receipt.\n\n```bash\n'+'\n'.join(verify)+'\n```\n').encode()
    data['SHA256.json']=json.dumps({k:[len(b),digest(b)] for k,b in sorted(data.items())},indent=2).encode()
    with ZipFile(o.out,'w',ZIP_DEFLATED,compresslevel=7) as zipfile:
        for k,v in sorted(data.items()):zipfile.writestr(k,v)
    with ZipFile(o.out) as zipfile:
        if zipfile.testzip() is not None:raise ValueError('deflate CRC')
        for k,(n,h) in json.loads(zipfile.read('SHA256.json')).items():
            b=zipfile.read(k)
            if len(b)!=n or digest(b)!=h:raise ValueError(k)
    print(json.dumps(dict(path=str(o.out),bytes=o.out.stat().st_size,members=len(data),sha256=digest(o.out.read_bytes()))))


if __name__=='__main__':
    main()
