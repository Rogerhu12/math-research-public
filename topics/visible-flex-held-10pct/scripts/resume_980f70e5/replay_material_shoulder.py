"""Reconstruct the new material-coordinate shoulders from the smaller preceding chart and exact saved controls."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
import numpy as np


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def unpack(path,out):
    d=json.loads(path.read_bytes());values={}
    for row in d['fields']:
        dtype=np.dtype(row['dtype']);v=row['values']
        if np.issubdtype(dtype,np.floating):v=[float.fromhex(x) for x in v]
        values[row['name']]=np.asarray(v,dtype=dtype).reshape(row['shape'])
    np.savez_compressed(out,**values);assert sha(out)==d['array']
    return out


def main():
    a=argparse.ArgumentParser(description=__doc__)
    for n in ('prior','out'):a.add_argument('--'+n,type=Path,required=True)
    a.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parents[1])
    a.add_argument('--levels',type=int,default=3);args=a.parse_args();assert 1<=args.levels<=4
    here=Path(__file__).resolve().parent;s=args.scripts.resolve();out=args.out.resolve();out.mkdir(exist_ok=True,parents=True)
    p=here/'parameters/keep-material-shoulder';series=json.loads((p/'series.json').read_bytes())
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,[here,s/'resume_980f70e5',s,s/'resume_a1252693/geometry',s/'resume_a1252693/twofold',s/'resume_605683e0/regular_prefix',s/'resume_closed'])), 'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    prev=args.prior;assert sha(prev)==series['original_R211_shoulder']
    for i,step in enumerate(series['stages'][:args.levels]):
        ctrl=p/step['control'];assert sha(ctrl)==step['control_file']
        packet=unpack(ctrl,out/(f'control-{i}.npz'));path=out/(f'shoulder-{i}.npz')
        name=step['program'];cmd=[sys.executable,here/name,step['input_argument'],prev,step['control_argument'],packet,'--out',path.with_suffix('.json'),*step['options']]
        subprocess.run(cmd,check=True,env=env);assert sha(path)==step['shape'],(path,sha(path),step['shape'])
        prev=path


if __name__=='__main__':main()
