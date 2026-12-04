"""Read signed native geometry, controls and natural tangent blocks independently of the incomplete #65 G3 equilibrium."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import member
from contact_H020_phase_radial_chart_4f20805d import native_blocks

def read_source(reg,folder,*,download):
    official=BASE/reg['receipt_path']
    check(digest(official)==reg['receipt_sha256'],'Different original producer receipt')
    run=json.loads(official.read_bytes())
    check(run['run_id']==reg['run'] and run['case']==reg['case'] and run['source_sha']==reg['source_sha']
          and run['script_sha256']==reg['producer_sha256'] and run['solver_step']==reg['solver_step'],
          'Different original producer or status')
    path=Path(folder)/(str(reg['artifact_id'])+'.zip')
    if download and not path.exists():
        from contact_H020_direct_fine_phase_resume_4f20805d import partial_zip
        path=partial_zip(reg,Path(folder))
    check(path.stat().st_size==reg['zip_bytes'] and digest(path)==reg['zip_sha256'],'Wrong native frame archive')
    n=reg['size']
    with ZipFile(path) as pack:
        src=json.loads(member(pack,run,'ritz_summary.json'))
        check(src['plan_sha256']==reg['plan_sha256'] and src['stage']==reg['stage']
              and src['target_frame_identity']==reg['target_frame_identity'],'Different measured natural metric')
        if 'target_frame' in src:files=src['target_frame']['files']
        else:files=src['terminal_arrays']['files']
        def array(key,want):
            s=files[key];data=member(pack,run,s['path'])
            check(sha256(data).hexdigest()==s['npz_sha256'],'Different array file '+key)
            with np.load(BytesIO(data),allow_pickle=False) as f:v=f['values'].copy()
            check(v.shape==want and raw(v)==s['raw_sha256'],'Wrong native array '+key)
            return v
        H=np.concatenate([array('H0_rows_'+str(i),(min(n-i,256),n)) for i in range(0,n,256)])
        A=array('A',(6,n))
    check(raw(H)==reg['target_frame_identity']['H0_sha256'] and raw(A)==reg['target_frame_identity']['A_sha256'],'Wrong combined native frame')
    return A,H


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--archives',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();reg=json.loads(a.plan.read_bytes())
    parent=read_source(reg['phase_K16'],a.archives,download=False);bulk=read_source(reg['bulk_K20'],a.archives,download=False)
    _,_,checked=native_blocks(*parent,*bulk)
    answer=dict(plan_sha256=digest(a.plan),signed_native_overlap=checked,
                source_roles={'phase_K16':'Native frame definition shared by the actual fine-pad K16 continuation',
                              'bulk_K20':'Reference Koiter stiffness and six original upper constraints only'},
                missing_target_cross_terms=204*12,
                status='Native overlap measured. No loaded K20 phase equilibrium, source-gradient test or completed bordered tangent is asserted.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(answer,indent=2,sort_keys=True)+'\n',encoding='utf-8')


if __name__=='__main__':main()
