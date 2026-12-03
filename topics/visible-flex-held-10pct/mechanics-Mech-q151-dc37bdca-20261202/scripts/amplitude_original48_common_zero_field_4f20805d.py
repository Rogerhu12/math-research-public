"""Recover the signed common zero state and its actual complete G5 gradient at a specified thickness and scale."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import amplitude_stepwise_positive_fixed_curves_4f20805d as path

radial,require,nested=path.radial,path.require,path.nested


def recover(a,starter,common,c,model,tmp):
    source=starter['actual_natural_metric']
    producer=source['producer']
    run,att,case,_,_=producer.split('/')
    manifest=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(manifest)==source['manifest_sha256'],'Different common-zero producer')
    mf=json.loads(manifest.read_bytes())
    require(mf['solver_step']=='success' and mf['case']==case,'Unmeasured source anchors')
    files=mf['outputs'];label=c['case_label']+'-zero90'
    take=lambda ns:path.previous.spectrum.fetch_members(a,producer,sorted(set(ns)),tmp)[0]
    root=take(['source.json','anchor_summary.json'])
    summary=json.loads((root/'anchor_summary.json').read_bytes())
    src=json.loads((root/'source.json').read_bytes())
    require(radial.sha(root/'source.json')==source['documents']['source.json'] and
        radial.sha(root/'anchor_summary.json')==common['summary_sha256'] and
        summary['contract']==src['contract'] and src['plan_sha256']==starter['original_anchor_plan_sha256'],
        'Different completed anchor family or source contract')
    expected={i['case_label']+'-'+v:i['h_mm'] for i in common['registered_cases'] for v in ('zero90','well30')}
    pts=summary['points']
    require(set(expected)==set(pts) and label in pts and not any(v['same_field_G5_reused'] for v in pts.values()),
            'A different source G5 group requires its original signed inventory')
    t=pts[label]
    pp='points/'+label+'/progress.json';take([t['result'],pp])
    d=json.loads((root/t['result']).read_bytes());pr=json.loads((root/pp).read_bytes())
    require(d['label']==label and d['source_stationarity_both'] and d['control']==dict(degree=90.,target_mm=0.) and
        d['scale']==model.scale==c['scale'] and d['size']==c['size'] and d['h_mm']==c['h_mm'] and
        d['field']==pr['field']==t['field'] and d['node_contract']==pr['contract'] and
        t['sha256']==radial.sha(root/t['result'])==common['point_sha256'] and d['n_coeff']==model.size==2985 and
        max(abs(model.grid.q[model.rings]-d['material_ring_q']))<1e-12,'Different signed zero state')
    xs={n:v['field']['x_sha256'] for n,v in pts.items()}
    group=nested.signature(dict(contract=summary['contract'],source_G5=d['G5_numeric_layout'],fields=xs))
    folder='G5_fields/'+group
    cursor=folder+'/cursor.json'
    require(cursor in files and files[cursor]['sha256']==common['cursor_sha256'],'Different G5 common-field row group')
    take([cursor]);ptr=json.loads((root/cursor).read_bytes())
    archive=folder+'/'+ptr['file']
    require(ptr['contract']==group and ptr['blocks']==556 and ptr['file']=='source_block_556.npz' and
        ptr['sha256']==files[archive]['sha256']==common['accumulator_sha256'],'Incomplete original G5 material sum')
    f=d['field']
    take([archive,f['member'],pr['sample_witness']['file']])
    require(radial.sha(root/f['member'])==f['npz_sha256'] and
        files[f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'],'Common-field payload changed')
    x=nested.checked_x(root/f['member'],f['x_sha256'],d['node_contract'])
    path.corrector.verify_witness(SimpleNamespace(out=root),pr,model,d['control'],x)
    keys=sorted(set((xs[k],h) for k,h in expected.items()))
    idx=keys.index((f['x_sha256'],c['h_mm']))
    with np.load(root/archive,allow_pickle=False) as z:
        require(z['gradient'].shape==(len(keys),model.size) and z['energy'].shape==(len(keys),2),'Wrong common-zero array shape')
        g=z['gradient'][idx].copy()
        old=d['G5']
        de=max(abs(z['energy'][idx]-[old[j] for j in ('membrane_J','bending_J')]))
        ds=max(abs(z['peak'][idx]-[old[j] for j in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')]))
        require(np.isfinite(g).all() and de<=2e-14 and ds<=1e-13,'Wrong original common-zero gradient row')
    return x,g,d,dict(producer=producer,point_sha256=t['sha256'],common_source_contract=d['node_contract'],
        common_field=f,original_G5_accumulator_sha256=ptr['sha256'],complete_G5_source_blocks=556,
        signed_gradient_row=idx,original_G5_gradient_sha256=radial.digest(g),G3_full_l2=d['G3']['projected_l2'],
        actual_six_jet_relative_max=max(pr['resume_six_jet_relative']))
