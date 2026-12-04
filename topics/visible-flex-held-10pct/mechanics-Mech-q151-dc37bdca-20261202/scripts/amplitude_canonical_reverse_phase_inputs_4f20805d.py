"""Restore the three actual canonical H150 fields and their two archived source gradients."""
import json
from pathlib import Path
import numpy as np
import amplitude_H060_half_fields_joint_material_work_4f20805d as survey

radial,history,require=survey.radial,survey.history,survey.require


def read(a,p,tmp):
    points=[]
    for group in p['groups']:
        run,attempt,case,_,_=group['producer'].split('/')
        path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'
        manifest=history.geom.load_signed(path,'run.json',group['manifest_sha256'])
        require(str(manifest['run_id'])==run and manifest['case']==case and manifest['solver_step']=='success' and
                manifest['source_sha']==group['source_commit'] and manifest['script_sha256']==group['entry_sha256'],
                'Different actual phase history or first-point producer')
        documents=[]
        required={}
        for spec in group['points']:
            member,signature=spec['document'],spec['document_sha256']
            require(manifest['outputs'][member]['sha256']==signature,'Changed phase-point document')
            point=history.geom.load_signed(path/'output',member,signature)
            require(point['source_stationarity_both'] and point['h_mm']==.6 and point['scale']==1 and point['size']=='H150'
                    and point['n_coeff']==3009 and point['degree']==spec['degree'] and point['control']['target_mm'] is None
                    and point['field']['x_sha256']==spec['x_sha256'] and point['contract']==group['physical_contract'],
                    'Wrong material size, chart, phase or branch')
            for name in ('field','G3_force','G5_force'):
                r=point[name]
                data=manifest['outputs'][r['member']]
                key='x.npy' if name=='field' else 'g.npy'
                digest=r['x_sha256'] if name=='field' else r['g_payload_sha256']
                require(data['sha256']==r['npz_sha256'] and data['npy_raw_payload_sha256'][key]==digest and
                        r['x_sha256']==spec['x_sha256'],'Changed physical state or source gradient')
                required[r['member']]=r['npz_sha256']
            documents.append((point,spec))
        obtained={}
        missing=[]
        for member,sig in required.items():
            file=a.out/history.safe(member)
            if file.is_file() and radial.sha(file)==sig:
                obtained[member]=file
            else:
                missing.append(member)
        if missing:
            root,proof=survey.half.spectra.fetch_members(a,group['producer'],missing,tmp)
            require(proof['receipt_sha256']==group['manifest_sha256'] and
                    all(proof['members'][k]==required[k] for k in missing),'Changed signed archive members')
            obtained.update({k: root/history.safe(k) for k in missing})
        for point,spec in documents:
            field=point['field']
            x=history.nested.checked_x(obtained[field['member']],field['x_sha256'],point['node_contract'])
            gradients={}
            for label in ('G3','G5'):
                rec=point[label+'_force']
                require(rec['contract']==point['node_contract'] and not point[label]['active_C_nonnegative'] and
                        point[label]['stationarity_pass'] and point[label]['constraint_pose_pass'] and point[label]['C_mm']>1e-7,
                        'An endpoint or unresolved source point entered the interior history')
                with np.load(obtained[rec['member']],allow_pickle=False) as z:
                    require(z.files==['g'],'Unexpected physical force payload')
                    g=z['g'].copy()
                require(x.shape==g.shape==(3009,) and np.isfinite(g).all() and radial.digest(g)==rec['g_payload_sha256'],
                        'Different canonical source force')
                gradients[label]=g
            if points:
                prev=points[-1]
                parent=point['actual_previous_parent']
                require(parent['field']==prev['doc']['field'] and parent['degree']==prev['doc']['degree'] and
                        parent['node_contract']==prev['doc']['node_contract'] and
                        parent['document_sha256']==prev['source']['document_sha256'],'Different physical continuation edge')
            else:
                require(point['actual_previous_parent']['actual_natural_A_ancestry_preserved'],'Missing natural A ancestry')
            points.append(dict(doc=point,x=x,g=gradients,source=dict(spec,producer=group['producer'])))
    require([v['doc']['degree'] for v in points]==[5,10,15],'Unexpected phase path')
    return points
