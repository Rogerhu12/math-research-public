"""Read the signed two-rule physical fold center at M7 on its original 48×128 ring and its two saved complete tangents."""
import json
from pathlib import Path

import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
import fold_source_native_angle_4f20805d as enhanced
from fold_theta256_saved_arrays_4f20805d import unpack

require=fold.require


def recover(a,p,tmp):
    parent=p['parent']
    run,att,case,_,_=parent['producer'].split('/')
    mp=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(mp)==parent['receipt_sha256'],'Original source-center manifest changed')
    mf=json.loads(mp.read_bytes())
    require(str(mf['run_id'])==run and mf['case']==case and mf['solver_step']=='success','Wrong physical producer')
    names=['rule_pair.json']
    for key,entry in p['stages'].items():
        ptr=entry['progress']
        require(mf['outputs'][entry['field']]['npy_raw_payload_sha256']['x.npy']==parent['x_sha256'] and
                mf['outputs'][entry['index']]['sha256']==entry['index_sha256'] and
                mf['outputs'][ptr]['sha256']==entry['progress_sha256'],'Different K65 source pointers')
        names.extend((ptr,entry['field'],entry['index']))
    root,proof=spectrum.fetch_members(a,parent['producer'],names,tmp)
    pair=json.loads((root/'rule_pair.json').read_bytes())
    require(proof['receipt_sha256']==parent['receipt_sha256'] and proof['members']['rule_pair.json']==parent['rule_pair_sha256']
        and pair['both_center_equations_solved'] and pair['critical_h_radial_source_2pct'] and
        pair['native_grid']==[48,128,21,5] and pair['angle_deg']==a.angle and
        pair['contract']==parent['contract'],'Wrong original M7 center')
    result={}
    required=[]
    for label,entry in p['stages'].items():
        order=int(label[1:])
        ptr=Path(entry['progress'])
        doc=json.loads((root/ptr).read_bytes())
        c=pair['centers'][label]
        xp=root/entry['field']
        x,m,e=cp.load_state(xp,entry['npz_sha256'],fold.SCHEMA,a.plan_sha)
        rec=json.loads((root/entry['index']).read_bytes())
        covered=m['source_block_coverage']['full_section']
        require(c['checkpoint_file']==entry['field']==str(ptr.parent/doc['checkpoint_file']) and
            c['checkpoint_sha256']==doc['checkpoint_sha256']==entry['npz_sha256'] and
            m['x_sha256']==doc['x_sha256']==c['x_sha256']==parent['x_sha256'] and
            m['h_mm']==parent['h_mm'] and m['C_mm']==parent['C_mm'] and
            m['K']==p['K'] and m['M']==7 and m['mode']=='fold' and m['angle_deg']==a.angle and m['order']==order and
            m['source_sha256']==enhanced.source_id(a,a.fold_plan) and m['angular_extension_contract']==parent['contract'] and
            len(x)==15*p['K']*3+15 and c['observation']['negative']==0 and c['observation']['near_zero']==0 and
            c['observation']['fixed_section_minimum_resolved'],'Different actual M7 field or unresolved parent section')
        fold.trusted_parent(m)
        require(rec['phase']=='full_section' and rec['completed']==rec['total']==(328 if order==3 else 556) and
            covered['index_sha256']==entry['index_sha256'] and covered['contract_sha256']==rec['contract_sha256'] and
            covered['completed_blocks']==rec['completed'],'Incomplete final original physical tangent')
        for parts in rec['members'].values():
            required.extend(str(Path(entry['index']).parent/v['file']) for v in parts)
        result[order]=dict(x=x,m=m,e=e,index=root/entry['index'],receipt=dict(
            npz=entry['npz_sha256'],full_H_index=entry['index_sha256'],progress=entry['progress_sha256']))
    spectrum.fetch_members(a,parent['producer'],sorted(set(required)),tmp)
    for r in result.values():
        r['arrays']=unpack(r['index'],len(r['x']))
    return result
