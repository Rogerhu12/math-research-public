"""Restore the two actual M11/L3 low-amplitude fields and their complete even-angle G5 first variations."""
import hashlib
import json
from pathlib import Path

import numpy as np

import amplitude_actual_angular_M11_inputs_4f20805d as hierarchy
import amplitude_actual_angular_M7_three_anchors_4f20805d as integration
from fold_K65_angular_saved_inputs_4f20805d import polynomial

l4,angular,nested,spectra,radial,sweeps,require=(hierarchy.l4,hierarchy.angular,hierarchy.nested,
    hierarchy.spectra,hierarchy.radial,hierarchy.sweeps,hierarchy.require)


def submatrix_sha(matrix,indices):
    h=hashlib.sha256()
    for at in range(0,len(indices),48):
        block=matrix[np.ix_(indices[at:at+48],indices)]
        h.update(np.ascontiguousarray(block,dtype='<f8').view(np.uint8))
    return h.hexdigest()


def restore_fields(a,p,tmp):
    """Return (M11/L3 model, states, [signed G3,G5], proof) for the existing angular union reader."""
    for name,h in p['sources'].items():
        require(radial.sha(a.base/name)==h,'Different restoration implementation')
    original=l4.signed(a,p['original_plan'],p['original_plan_sha256'])
    plans={k:l4.signed(a,*z) for k,z in original['geometry'].items()}
    l2,l3,l4plan=map(plans.get,('L2','L3','L4'))
    require(all(radial.sha(a.cache/n)==v for n,v in l2['material'].items()),'Different frozen material source')
    base=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    base._geom=radial.Q151Geometry.from_cache(a.cache)
    f1=l4.previous.mer.build(base,l2['parent_knots'])
    f2,_=l4.previous.deeper.build(f1,np.asarray(l2['target_extra_positive_q']))
    f3,_=l4.recovered.broad.build(f2,np.asarray(l3['target_source_q']))
    f4,_=l4.bands.build(f3,l4plan['target_source_bands'],l4plan['maximum_source_knot_offset'])
    m7,_=angular.build(f4,7)
    m9,_=angular.build(m7,9)
    m11,structure=angular.build(m9,11)
    model,old=m11.parent,m9.parent
    ids=model.angular_parent_indices
    require((m11.size,m9.size,model.size,old.size)==(7743,6399,7191,5943) and
        np.array_equal(m11.parent_indices[ids],m11.angular_parent_indices[m9.parent_indices]) and
        np.max(abs(model.observables[:,ids]-old.observables))<1e-10 and
        np.max(abs(model.gauge[:,ids]-old.gauge))<1e-10,'Wrong M11/L3-to-M9/L3 physical subspace')
    run,att,case,_,_=p['producer'].split('/')
    mf_path=a.base/'results/runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(mf_path)==p['manifest_sha256'],'Different M11 manifest')
    mf=json.loads(mf_path.read_bytes())
    require(mf['source_sha']==p['source_sha'] and mf['script_sha256']==p['producer_script_sha256'] and
            mf['solver_step']=='success','Wrong M11 source')
    names=['source.json','summary.json',*[k for k in mf['outputs'] if k.startswith('reference_matrices/'+p['contract']+'/')]]
    for name,z in p['states'].items():
        names.extend(['points/'+name+'/'+k for k in ('result.json','fine_bank.json','states/fine_response.npz')])
        names.append(z['field']['member'])
    root,origin=spectra.fetch_members(a,p['producer'],names,tmp)
    members=origin.pop('members')
    require(members['source.json']==p['source_doc_sha256'] and members['summary.json']==p['summary_sha256'],
            'Changed M11 source or summary')
    source=json.loads((root/'source.json').read_bytes())
    sm=json.loads((root/'summary.json').read_bytes())
    require(sm['complete'] and sm['contract']==source['contract']==p['contract'] and
            source['hierarchy']==structure and source['plan_sha256']==p['original_plan_sha256'],'Wrong registered hierarchy')
    mats,proof=sweeps.take_metric(root,p['contract'],m11.size)
    H=mats.pop('direct')
    require(proof['source_blocks']==328 and proof['maximum_native_HVP_relative']<=2e-8 and
            radial.digest(H)==source['reference']['maximal']['physical_matrix_sha256']==p['M11_L4_natural_sha256'] and
            submatrix_sha(H,m11.angular_parent_indices)==source['reference']['original_full_L4_M9_SHA256']==p['M9_L4_natural_sha256'],
            'Different original natural source metric or its retained coordinates')
    model._reference=H[np.ix_(m11.parent_indices,m11.parent_indices)]
    del H,mats
    require(radial.digest(model._reference)==source['reference']['L3_M11_principal_SHA256']==p['M11_L3_natural_sha256'],
            'Wrong physical M11/L3 principal restriction')
    old._reference=model._reference[np.ix_(ids,ids)]
    rules=[]
    for options,reported in zip(radial.RULES,source['axes'],strict=True):
        new=radial.RadialRule(model._geom,*options)
        rule,_=polynomial(new,model._geom,reported['meta'])
        rules.append(rule)
    require(integration.rules_identity(rules)==source['axes'],'Changed original source Gauss rows, weights or azimuths')
    states={}
    for name in ('well30','zero90'):
        r=p['states'][name]
        prefix='points/'+name+'/'
        doc=json.loads((root/prefix/'result.json').read_bytes())
        cursor=json.loads((root/prefix/'fine_bank.json').read_bytes())
        field=doc['field']
        f=root/prefix/'states/fine_response.npz'
        require(sm['points'][name]['field']==r['field']==field and
            members[prefix+'result.json']==sm['points'][name]['result_sha256']==r['document_sha256'] and
            members[field['member']]==field['npz_sha256'] and
            mf['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy']==field['x_sha256'] and
            doc['G3_source_pass'] and doc['G5_source_pass'] and doc['physical_pass'] and doc['complete'] and
            doc['M9_raw']==old.size and doc['M11_raw']==model.size and doc['original_ring_q']==model.grid.q[model.rings].tolist() and
            doc['contract']==p['contract'],'Wrong actual low-amplitude state or parent source')
        x=nested.checked_x(root/field['member'],field['x_sha256'],p['contract'])
        first=nested.signature(dict(origin=p['contract'],name=name,x=field['x_sha256']))
        sig=l4.reading.signature(dict(origin=first,fields=[field['x_sha256']],rule=rules[1].meta,metric='proper_Kabsch_area_A'))
        require(cursor['contract']==sig and cursor['blocks']==cursor['total']==556 and
            members[prefix+'fine_bank.json']==r['cursor_sha256'] and
            cursor['sha256']==members[prefix+'states/fine_response.npz']==r['G5_accumulator_sha256'],
            'Incomplete original even-angle G5 accumulator')
        with np.load(f,allow_pickle=False) as z:
            require(str(z['contract'])==sig and int(z['completed'])==556,'Different original physical G5 field group')
            g=z['gradient'].copy()
            moments=z['moments'].copy()
            measured=np.r_[z['energy'],z['peak'],float(z['area'])]
        want=[doc['G5'][k] for k in ('membrane_J','bending_J','quadrature_mid_abs',
              'quadrature_exterior_abs','quadrature_interior_abs','min_area_ratio')]
        require(radial.digest(g)==r['G5_gradient_raw_sha256'] and g.shape==(7191,) and np.isfinite(g).all() and
            np.array_equal(measured,want) and moments.shape==(1,27) and np.isfinite(moments).all() and
            radial.digest(moments)==r['G5_moments_raw_sha256'] and l4.reading.registration.restored(moments[0]).blocks==556,
            'Different G5 gradient, energy, strain, material area or B moments')
        row=dict(degree=30. if name=='well30' else 90.,target_mm=None if name=='well30' else 0.)
        off,rows=model.projected_equator(np.deg2rad(row['degree']))
        require(max(abs(off+rows@x-[doc['G5']['C_mm'],doc['G5']['S_mm']]))<=1e-8 and
                max(abs(model.gauge@x))<=1e-8,'Different physical control or pose')
        states[name]=dict(model=model,retained_model=old,x=x,row=row,gradient_G5=g,
            G5_registration_moments=moments[0],doc=doc,spec=r)
    return model,states,rules,dict(producer=origin,source_M11_contract=p['contract'],
        natural_source_blocks_reused=328,new_natural_matrices=0,new_even_source_blocks=0,
        actual_M11_L3_natural_sha256=p['M11_L3_natural_sha256'],actual_M9_L3_principal_sha256=radial.digest(old._reference),
        retained_M9_L3_indices_in_M11_L3_sha256=radial.digest(ids),
        original_reported_M9_basis_recomputed_bitwise=False)
