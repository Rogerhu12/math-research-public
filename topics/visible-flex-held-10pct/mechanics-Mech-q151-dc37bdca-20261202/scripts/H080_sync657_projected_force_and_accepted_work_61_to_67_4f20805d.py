"""Read directions and the paired work of accepted states 62 through 67."""
from argparse import ArgumentParser
import json
from hashlib import sha256, file_digest
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import numpy as np

def verify(archive, plan):
    spec=json.loads(plan.read_bytes())['archive']
    assert archive.stat().st_size==spec['archive_bytes']
    with archive.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()==spec['archive_sha256']
    def raw(v):return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()
    with ZipFile(archive) as z:
        def read(f):return z.read('saved_basis_positive32_epoch/'+f)
        def arr(f):return np.load(BytesIO(read(f)),allow_pickle=False)
        history=json.loads(arr('accepted_material_field.npz')['metadata'].item())['history']
        assert len(history)==67 and spec['run_id']==48569400177
        rows=[]
        for i in range(61,len(history)+1):
            folder='surface_search/%d/'%i
            v=arr(folder+'direction.npz')
            m=json.loads(v['metadata'].item())
            assert m['i']==i and all(raw(v[k])==m['payload'][k] for k in v.files if k!='metadata')
            g=v['g']
            h=history[i-1]
            assert h['x']==m['x'] and h['d']==m['d'] and g.shape==(652,) and np.isfinite(g).all()
            peak=lambda x:float(np.max(abs(x)))
            assert peak(g)==h['residual']
            k=int(np.argmax(abs(g)))
            row=dict(step=i,potential_Nmm=m['potential_Nmm'],zero_based=k,signed=float(g[k]),
                     before_last_18=peak(g[:632]),last_18=peak(g[632:650]),fingers=peak(g[650:]))
            if i>61:
                r=json.loads(read('surface_search/%d/decision_%s.json'%(i-1,float(h['alpha']).hex())))
                f,n,d=r['source_record']
                assert len(read(f))==n and sha256(read(f)).hexdigest()==d
                assert r['parent']==[prev['x'],prev['d']] and r['trial']==[m['x'],m['d']]
                assert r['trial_g']==m['g'] and r['parent_g']==prev['g']
                assert r['accepted'] and r['paired_work_Nmm']<=r['armijo_work_Nmm']<0
                row['work_Nmm']=r['paired_work_Nmm']
            prev=m
            rows.append(row)
    return dict(source=spec['run_id'],archive=spec['archive_id'],threshold=2e-5,fields=rows)

if __name__=='__main__':
    args=ArgumentParser(description=__doc__)
    args.add_argument('--archives',type=Path,required=True)
    a=args.parse_args()
    print(json.dumps(verify(a.archives/'16446002698.zip',
              Path('parameters/read_H080_sync657_after_61_steps_and_the_first_unassigned_ray_4f20805d.json')),
              allow_nan=False,indent=2))
