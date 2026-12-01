"""Independent one/two-lobe probes about the archived K48 held equilibria."""
import argparse,hashlib,json,subprocess,sys
from pathlib import Path
from zipfile import ZipFile
HERE=Path(__file__).resolve().parent
ARTIFACT=15523774544
SHA='73892779b92b54edaee1d594db659ce4e53ca60835feba124a852d00e369f9e4'
def main():
    p=argparse.ArgumentParser();p.add_argument('--cache',required=True,type=Path);p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();a.cache.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    archive=a.cache/f'{ARTIFACT}.zip'
    if not archive.exists():
        subprocess.run([sys.executable,str(HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'),
                        '--out',str(a.cache),str(ARTIFACT)],check=True)
    with archive.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
    if digest!=SHA:raise RuntimeError('Held K48 archive does not match the independently recorded source')
    paths=[];hashes={}
    with ZipFile(archive) as z:
        for deg in (45,90):
            members=[n for n in z.namelist() if 'k48-m14' in n and n.endswith(f'fullLobe-forward-{deg}.npz')]
            if len(members)!=1:raise RuntimeError(f'Expected one K48 {deg} degree state')
            payload=z.read(members[0]);dest=a.cache/Path(members[0]).name;dest.write_bytes(payload)
            paths.append(dest);hashes[dest.name]=hashlib.sha256(payload).hexdigest()
        records=[n for n in z.namelist() if Path(n).name=='heldPathPositive-extra-s40-u128-k48-m14-w0.05-centralEven-fullLobe.json']
        if len(records)!=1:raise RuntimeError('Missing original controlled-state receipt')
        (a.out/'source_held48.json').write_bytes(z.read(records[0]))
    (a.out/'source.json').write_text(json.dumps(dict(run=46713691421,artifact=ARTIFACT,zip_sha256=digest,
        state_sha256=hashes,meaning='Fixed high-order background; material-angle sensors and nominal phase fixed during these low-mode probes.'),indent=2)+'\n')
    subprocess.run([sys.executable,'-m','py_compile',str(HERE/'held_transverse.py')],check=True)
    cmd=[sys.executable,str(HERE/'held_transverse.py'),'--cache',str(a.cache),
         '--inputs',*map(str,paths),'--probe-K','12,16','--width','.05','--step','.05','--out',str(a.out/'held_transverse.json')]
    print('RUN',' '.join(cmd),flush=True);subprocess.run(cmd,check=True)
if __name__=='__main__':main()
