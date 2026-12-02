"""Freeze both completed H150/45 readback jobs and their calculated adjacent comparison."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def data(path):
    b=path.read_bytes()
    return json.loads(b),dict(path=path.resolve().relative_to(ROOT).as_posix(),sha256=hashlib.sha256(b).hexdigest())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--coarse-receipt',type=Path,required=True)
    p.add_argument('--fine-receipt',type=Path,required=True)
    p.add_argument('--comparison',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    files={};jobs={};states=[];g4=[]
    for k,path in ((80,a.coarse_receipt),(96,a.fine_receipt)):
        rr,ref=data(path)
        if rr['job']!=f'H15045-K{k}' or not rr['completeReadback'] or rr['originalRun']!=46743470285:
            raise ValueError('Expected a completed H150 45-degree field readback')
        jobs[str(k)]=dict(**ref,run=int(rr['run_id']),sourceCommit=rr['source_sha'])
        for suffix in ('source','G4'):
            filename=f'H150-K{k}-{suffix}.json'
            obj,ident=data(path.parent/filename)
            if rr['hashes'][filename]!=ident['sha256']:
                raise ValueError('Readback output SHA-256 mismatch')
            files[filename]=ident
            if suffix=='source':
                if obj['K']!=k or obj['phaseDeg']!=45 or obj['originalRun']!=46743470285:
                    raise ValueError('Wrong archived H150 field')
                states.append(obj['stateSHA256'])
            else:g4.append(ident['sha256'])
    comp,files['comparison.json']=data(a.comparison)
    if comp['states']!=states or comp['G4Outputs']!=g4 or not comp['bothStationary']:
        raise ValueError('Comparison does not refer to the two stationary H150 readbacks')
    if comp['allCheckedTargetsPassed']:
        raise ValueError('The K80/K96 comparison passed; an extension request is unnecessary')
    out=dict(size='H150',phaseDeg=45,originalRun=46743470285,originalK96StateSHA256=states[1],
             readbackReceipts=jobs,files=files,levels=[112,128,144,160,176,192])
    a.out.write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
