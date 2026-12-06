"""Extract the reference metric and frozen boundary states without any new solve."""
from pathlib import Path
from zipfile import ZipFile
import hashlib,json,shutil,tempfile
import numpy as np

def digest(path):
    with path.open('rb') as inp:
        return hashlib.file_digest(inp,'sha256').hexdigest()

def one(archive,name,out,ref):
    with ZipFile(archive) as z:
        hits=[m for m in z.namelist() if Path(m).name==name]
        if len(hits)!=1:
            raise ValueError((archive,name,hits))
        with z.open(hits[0]) as src,tempfile.TemporaryFile() as dst:
            shutil.copyfileobj(src,dst);dst.seek(0)
            data=np.load(dst)
            s=data['s']
            if ref:
                y=data['y'];j=data['jets']
                if np.any(np.diff(y)<=0) or j.shape!=(len(y),len(s),6,3):
                    raise ValueError('invalid reference layout')
                for station in (.30,.34,.94,.98,1.22,1.34):
                    if np.min(abs(y-station))>1.e-12:
                        raise ValueError(('unrepresented clock seam',station))
                pack=dict(s=s,y=y,jets=j,phase=data['phase'])
            else:
                v=data['v']
                if abs(v[-1]-.30)>1.e-11:raise ValueError(('wrong hard material radius',v[-1]))
                pack=dict(s=s,v=v[-1:],phase=data['phase'],jets=data['jets'][-1:],N=data['N'][-1:])
            np.savez_compressed(out/name,**pack)
    return dict(filename=name,bytes=(out/name).stat().st_size,sha256=digest(out/name),
                s=len(s),phase=float(pack['phase']),shape=list(pack['jets'].shape))
def main():
    out=Path('retained');out.mkdir(exist_ok=True);rows=[]
    old=Path('data/previous.zip');near=Path('data/near.zip')
    rows.append(one(old,'d180-phase0-whole-upper.npz',out,True))
    for i in range(7):
        rows.append(one(old if i<5 else near,f'd180-phase{i}-negative-belt.npz',out,False))
    report=dict(parent_archives={p.name:digest(p) for p in (old,near)},retained=rows,previous_solutions_repeated=0)
    (out/'provenance.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':main()
