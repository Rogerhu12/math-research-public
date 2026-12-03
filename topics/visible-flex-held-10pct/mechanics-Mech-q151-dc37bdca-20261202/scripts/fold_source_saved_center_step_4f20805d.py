"""Check the next radial quadrature or nested K for a real signed 90-degree fold center."""
import argparse
import gc
import json
import shutil
import tempfile
import time
from pathlib import Path

import numpy as np
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_source_K33_from_G5_4f20805d import portable

require=fold.require


def state(a,which,digest,tmp):
    name='states/'+digest+'.npz'
    folder,proof=spectrum.fetch_members(a,which,['progress.json',name],tmp)
    p=json.loads((folder/'progress.json').read_bytes())
    x,m,e=cp.load_state(folder/name,digest,fold.SCHEMA,a.plan_sha)
    require(p['checkpoint_sha256']==digest==proof['members'][name] and p['checkpoint_file']==name and
            p['x_sha256']==m['x_sha256'] and p['status']==m['status'] and p['run_identity']==m['run_identity'],
            'Inconsistent saved fold checkpoint')
    return folder/name,x,m,e,proof


def run(a,tmp,plan,request):
    seed=request['parent']
    stored=state(a,seed['producer'],seed['npz_sha256'],tmp)
    path,x,m,e,proof=stored
    require(seed['receipt_sha256']==proof['receipt_sha256'] and
            seed['document_sha256']==proof['members']['progress.json'] and m['x_sha256']==seed['x_sha256']
            and m['angle_deg']==90 and m['mode']=='fold' and m['K']==seed['K'] and m['order']==seed['order']
            and m['h_mm']==seed['h_mm'] and m['C_mm']==seed['C_mm'],'Different signed physical fold center')
    fold.trusted_parent(m)
    require(((a.K,a.order)==(m['K'],5) and m['order']==3) or
            ((m['K'],a.K) in ((25,33),(33,49)) and m['order']==5 and a.order==3),
            'Expected the independent G5 rule or the next supported strictly nested K')
    tag=f"K{m['K']}_G{m['order']}"
    a.from_state,a.from_sha=portable(a,plan,stored,tag,True)
    if a.resume:
        r,att,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results'/'runs'/r/f'extension-{att}-{case}'/'run.json').read_bytes())
        require(mf['script_sha256']==radial.sha(Path(__file__)),'Different fold continuation entry')
        path0,proof0=spectrum.fetch_members(a,a.resume,['step_contract.json','progress.json'],tmp)
        contract=json.loads((path0/'step_contract.json').read_bytes())
        require(contract['request_sha256']==a.request_sha,'Different original center or successor')
        prev=json.loads((path0/'progress.json').read_bytes())
        require(prev['K']==a.K and prev['order']==a.order and prev['mode']==a.mode,'Different continuation target')
        candidate=state(a,a.resume,prev['checkpoint_sha256'],tmp)
        if prev['status']=='solved':
            fold.trusted_parent(candidate[2])
            dest=a.out/prev['checkpoint_file']
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(candidate[0],dest)
            shutil.copy2(path0/'progress.json',a.out/'progress.json')
            radial.save(a.out/'resume_receipt.json',dict(producer=proof0,verified_complete=radial.sha(candidate[0])))
            return
        require(prev['status'] in ('assembling_source_section','assessed_source_section','outer_iteration_budget'),
                'Previous attempt has a physical failure needing inspection')
        a.from_state,a.from_sha=portable(a,plan,candidate,'partial',False)
        migration=a.out/'partial_parent_transfer.json'
        if migration.is_file():
            rec=json.loads(migration.read_bytes())
            if 'same_run_G5_validation_file' in rec:
                del rec['same_run_G5_validation_file']
                rec['original_center_validation_file']=tag+'_parent_transfer.json'
                radial.save(migration,rec)
        members=[n for n in mf['outputs'] if n=='source_block_receipts.json' or n.startswith('states/blocks/')]
        if 'source_block_receipts.json' in members:
            folder,_=spectrum.fetch_members(a,a.resume,members,tmp)
            a.from_block_index=folder/'source_block_receipts.json'
            a.from_block_sha=radial.sha(a.from_block_index)
        radial.save(a.out/'resume_receipt.json',dict(producer=proof0,verified_state=a.from_sha))
    del stored,x,e
    gc.collect()
    fold.run(a,plan)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','request'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--minutes',type=float,default=250.)
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    require(np.isfinite(a.minutes) and a.minutes>0,'Positive finite time budget required')
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha,'Changed center or target')
    request=json.loads(a.request.read_bytes())
    a.angle,a.K,a.order,a.mode=90,request['target_K'],request['target_order'],'fold'
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps=a.inner_steps=8
    a.deadline=time.monotonic()+a.minutes*60.
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    name,a.plan_sha=fold.PLANS[90]
    plan_file=a.base/'parameters'/name
    require(radial.sha(plan_file)==a.plan_sha,'Different original 64-ring fold plan')
    plan=json.loads(plan_file.read_bytes())
    radial.save(a.out/'step_contract.json',dict(request_sha256=a.request_sha,**request))
    fold.verify_one_ulp_replay()
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as work:
            a.fresh_native_grid=Path(work)/'fresh-native'
            a.fresh_native_grid.mkdir()
            run(a,Path(work),plan,request)
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',message=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(exc).__name__,message=str(exc)))
        raise
    finally:
        fold.save_block_manifest(a.out)


if __name__=='__main__':
    main()
