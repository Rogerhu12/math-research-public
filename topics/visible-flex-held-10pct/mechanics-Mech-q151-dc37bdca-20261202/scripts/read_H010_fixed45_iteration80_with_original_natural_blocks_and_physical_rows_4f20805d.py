"""Read the four original 45-degree residuals using the archived unconstrained H.1 border."""
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np

import read_H010_fixed45_four_actual_iteration80_residuals_4f20805d as original
import amplitude_H010_low30_nested_field_with_saved_physical_midpoint_border_4f20805d as physical

curve, shared = original.curve, original.shared
radial, require = original.radial, original.require


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==h for n,h in p['additionally_registered'].items()),
            'Different residual reader or material chart')
    failure=curve.inputs.document(a,p['original_stop'])
    request=curve.inputs.document(a,p['diagnostic_request'])
    require(failure==dict(plan_sha256=p['diagnostic_request']['sha256'],kind='ValueError',
                         reason='Different original H010 natural matrix, physical chart or source rules'),
            'Different original diagnostic stop')
    frame_reader=shared.measure.frame
    archive_reader=shared.mid.frame_data
    historical_border=curve.own_H010.original_border
    received={}

    def frame(a0,reg,tmp0,model):
        def data(*args,**kwargs):
            result=archive_reader(*args,**kwargs)
            received['stored_rows']=result[1].copy()
            return result
        with patch.object(shared.mid,'frame_data',data):
            F,ids,corr,metadata=frame_reader(a0,reg,tmp0,model)
        received.update(frame=F,selected=ids,correction=corr,old=model)
        return F,ids,corr,metadata

    def natural(a0,spec,tmp0,rules,chart):
        old=received['old']
        F=received['frame']
        rows,reconstruction,independent,_=shared.mid.angles.native_rows(old.canonical,F)
        J=np.vstack((old.gauge,old.observables))
        stored=received['stored_rows']
        sel=received['selected']
        correction=received['correction']
        registration=spec['own_completed_natural_border']
        history=curve.inputs.document(a0,registration['identity'])
        previous=history['field_and_midpoint_chart']
        manifest=curve.inputs.document(a0,registration['manifest'])
        ring=json.loads((a0.out/'midpoint_joint_equator.json').read_bytes())
        equal={k:chart[k]==previous[k] for k in physical.CHART}
        predicates=dict(thickness=spec['h_mm']==history['h_mm']==.1,
            run=str(manifest['run_id'])==str(registration['archive']['run_id']),
            original_job=manifest['source_sha']==registration['archive']['source_commit'] and
                         manifest['script_sha256']==spec['operators']['scripts/amplitude_H010_five_half_fields_shared_material_midpoints_4f20805d.py'],
            original_result=manifest['solver_step']==manifest['source_recovery']=='success',
            natural_matrix=history['single_natural_reference']['old_matrix_sha256']==spec['accepted_joint_matrix_sha256']==radial.digest(old._reference),
            phases=history['degrees']==spec['degrees']==[0,30,45,60,90], source_rules=history['source_rules']==[r.meta for r in rules])
        numeric=dict(original_row_max=float(np.max(abs(rows-stored))),
            constraint_max=float(np.max(abs(J[:,sel]@correction+rows))),
            independent_six_jet_max=float(np.max(independent)),model_size=old.size)
        radial.save(a.out/'actual_45_material_row_replay.json',dict(original=previous,current=chart,equal=equal,
            predicates=predicates,numeric=numeric,physical_rings=ring,archived_raw_row_sha256=radial.digest(stored)))
        require(all(predicates.values()) and all(equal[k] for k in physical.MATERIAL) and
                old.size==3009 and F['rank']==36 and stored.shape==rows.shape==(8,36) and
                chart['joint_rows_sha256']==radial.digest(J) and chart['raw_extra_rows_sha256']==radial.digest(rows) and
                max(numeric['constraint_max'],numeric['original_row_max'])<1e-8 and
                numeric['independent_six_jet_max']<=shared.mid.angles.material.SAMPLER_GATE and
                ring['source_arrays']==53 and ring['seed_degrees']==list(range(0,181,5)) and
                max(ring[k] for k in ('maximum_row_error','maximum_offset_error','maximum_seed_error'))<1e-8,
                'Different measured H.1 natural matrix, source rule or physical section; see actual_45_material_row_replay')
        original_keys="('original_coordinate_indices','joint_rows_sha256','raw_extra_rows_sha256',\n                 'canonical_centers_sha256','transformation_sha256','angular_values_deg')"
        load=physical.translate(historical_border,[(original_keys,'material_keys')],material_keys=physical.MATERIAL)
        return load(a0,spec,tmp0,rules,chart)

    with patch.object(shared.measure,'frame',frame),patch.object(curve.own_H010,'original_border',natural):
        return original.run(a,request,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
