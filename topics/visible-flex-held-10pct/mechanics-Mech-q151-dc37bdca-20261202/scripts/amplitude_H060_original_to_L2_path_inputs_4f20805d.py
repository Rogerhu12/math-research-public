"""Recover the original 48-ring K17 field chains and the actual H060 L2 phase anchor."""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_real_L1_to_L2_three_anchors_4f20805d as local
import amplitude_radial_equilibrium_4f20805d as radial


def signed(a,p,sha):
    path=a.base/p
    local.require(radial.sha(path)==sha,'Different signed input '+p)
    return json.loads(path.read_bytes())


def capture(a,p,tmp):
    plan=signed(a,p['L2_plan'],p['L2_plan_sha256'])
    r=signed(a,p['L2_reception'],p['L2_reception_sha256'])
    known=signed(a,p['native_path_summary'],p['native_path_summary_sha256'])
    desc=signed(a,p['source90_receipt'],p['source90_receipt_sha256'])
    local.require(all(radial.sha(a.cache/name)==v for name,v in plan['material'].items()) and
                  known['grid']==[48,128,17,5] and known['h_mm']==.6 and
                  list(radial.DEFAULT_SOURCE)==p['original_native'],'Different original case or material')
    old=radial.FreeShell(a.cache,48,128,17,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    old._geom=radial.Q151Geometry.from_cache(a.cache)
    standard=nested.nested_shell(old,57)
    lower=local.mer.build(standard,plan['parent_knots'])
    model,basis=local.deeper.build(lower,np.asarray(plan['target_extra_positive_q']))
    local.require(old.natural_C==model.natural_C and model.grid.q[model.rings].tolist()==plan['original_control_ring_q']
                  and old.size==576 and model.size==2985,'Material rings, gauges or space changed')
    tables={}
    files={}
    for kind in ('amplitude','cycle'):
        req=SimpleNamespace(base=a.base,archive=None,source=radial.DEFAULT_SOURCE,kind=kind)
        path,receipt_path,manifest=radial.archive_source(req,tmp)
        doc=json.loads(path.read_bytes())
        local.require(radial.sha(path)==known['source_outputs_sha256'][path.name] and
                      radial.sha(receipt_path)==p['native_manifest_sha256'] and
                      manifest['source_sha']==known['source_revision'] and doc['stationarity_gate']==radial.GATE and
                      doc['raw_angles_deg']==list(old.angles) and abs(doc['C0_mm']-old.natural_C)<1e-10,
                      'Original signed coefficient path differs')
        records=radial.verified_rows(path,radial.choose_root(path.parent/'states',path,doc),doc,manifest)
        local.require(len(records)==(250 if kind=='amplitude' else 74),'Incomplete original parent chain')
        for i,e in enumerate(records):
            e['ordinal']=i
        tables[kind]=records
        files[kind]=dict(path_sha256=radial.sha(path),signature=doc['checkpoint_signature'])
    anchors={}
    names=[]
    for label in ('full90','well30','zero90'):
        names.extend([r['states'][label]['corrected']['member'],label+'_local_result.json'])
    folder,proof=spectrum.fetch_members(a,p['L2_producer'],names,tmp)
    local.require(proof['receipt_sha256']==r['receipt_sha256'],'Genuine L2 producing archive differs')
    for label in ('full90','well30','zero90'):
        official=r['states'][label]
        point=official['corrected']
        n=label+'_local_result.json'
        local.require(proof['members'][point['member']]==point['npz_sha256'] and
                      proof['members'][n]==official['output_sha256'],'Genuine L2 anchor differs')
        doc=json.loads((folder/n).read_bytes())
        z=nested.checked_x(folder/point['member'],point['x_sha256'],point['contract'])
        local.require(doc['field']==point and doc['G3_G5']['all_required_adjacent_2pct'] and
                      doc['two_complete_space_gradient_gates'],'L2 anchor no longer source-qualified')
        degree=30 if label=='well30' else 90
        off,A=model.projected_equator(np.deg2rad(degree))
        require_control=off+A@z-[doc['G5']['C_mm'],doc['G5']['S_mm']]
        local.require(z.shape==(model.size,) and np.max(abs(require_control))<1e-8 and np.max(abs(model.gauge@z))<1e-8,
                      'Signed anchor did not retain its material control and body frame')
        anchors[label]=dict(x=z,record=point,G3=doc['G3'],G5=doc['G5'])
    anchors['natural0']=dict(x=np.zeros(model.size),record=dict(exact_model_identity='X=A',C_mm=model.natural_C),
        G3=dict(total_J=0.,C_reaction_N=0.),G5=dict(total_J=0.,C_reaction_N=0.))
    corrections={r['ordinal']:r for r in desc['source_parents_and_signed_new_outputs']}
    path90=f"{desc['run']}/{desc['attempt']}/{desc['case']}/{desc['artifact_id']}/{desc['artifact_zip_sha256']}"
    needed={}
    for chain in p['routes']:
        for entry in chain['points']:
            matches=[e for e in tables[chain['kind']] if e['group']==chain['original_history'] and
                     e['degree']==entry['degree'] and (chain['kind']=='cycle' or e['idx']==entry['index'])]
            local.require(len(matches)==1,'No unique signed original state for '+entry['label'])
            e=matches[0]
            base=dict(kind=chain['kind'],old_history=e['group'],ordinal=e['ordinal'],index=e['idx'],angle=e['degree'],
                      parent_x_sha256=e['parent'],original_npz_sha256=e['npz_sha256'],original_x_sha256=e['x_sha256'])
            with np.load(e['path'],allow_pickle=False) as zz:
                x=zz['x'].copy()
            if chain['kind']=='amplitude' and e['degree']==90 and e['group']=='from-full' and e['ordinal'] in corrections:
                i=e['ordinal']
                n=f'p{i}/states/radial_equilibrium.npz'
                meta=f'p{i}/radial_equilibrium.json'
                folder,source=spectrum.fetch_members(a,path90,[n,meta],tmp)
                v=corrections[i]
                local.require(source['receipt_sha256']==desc['receipt_sha256'] and
                    source['members'][n]==v['corrected_npz_sha256'] and source['members'][meta]==v['individual_result_sha256']
                    and v['source_x_sha256']==e['x_sha256'],'Wrong preceding K17 source correction')
                point=json.loads((folder/meta).read_bytes())
                x=nested.checked_x(folder/n,v['corrected_x_sha256'],point['contract_sha256'])
                local.require(point['coarse_complete'],'Original source K17 field was incomplete')
                base.update(actual_K17_source_corrected=True,source_member=n,source_npz_sha256=source['members'][n],
                            corrected_K17_x_sha256=v['corrected_x_sha256'])
            row=dict(degree=e['degree'],target_mm=e['row']['target_mm'] if chain['kind']=='amplitude' else None)
            y,transfer=nested.transfer(old,model,x,row)
            local.require(entry['label'] not in needed,'Repeated requested path node')
            needed[entry['label']]=dict(seed=y,source=base,transfer=transfer,row=row)
    return model,lower,needed,anchors,dict(official_K17_paths=files,
        archived_L2_anchors={n:t['record'] for n,t in anchors.items()},hierarchy=basis,
        material_ring=model.grid.q[model.rings].tolist())
