"""Read the 37 archived material control examples and the actual first loaded shell on the restored H150 frame."""
from pathlib import Path
import numpy as np

import amplitude_archived_canonical_material_frame_4f20805d as native


def observe(a,docs,model):
    entry=native.radial.sha(Path(__file__))
    _,capture,transport=a.archived_material
    parent=capture['identity']['accepted_point']
    point=docs[parent['document']]
    native.require(model.scale==1. and model.size==3009 and point['field']==parent['field']
                   and point['contract']==parent['contract'],'Expected the original H-size material coordinates')
    old=docs['source.json']['native_coordinate_replay']['actual_native_seed_controls']
    native.require([v['degree'] for v in old]==list(range(0,181,5)),'Missing the original 37 control examples')
    measured=[]
    for actual in old:
        deg=actual['degree']
        x=model.phase_seed(float(deg))
        row=native.history.canonical.physical_rows(model,x,float(deg))
        d=np.asarray(row['C_S_mm'])-actual['C_S_mm']
        g=np.asarray(row['gauge_rows'])-actual['gauge_rows']
        measured.append(dict(degree=deg,registered_C_S_mm=actual['C_S_mm'],current_C_S_mm=row['C_S_mm'],
                             C_S_difference_mm=d.tolist(),maximum_abs_gauge_row_difference=float(np.max(abs(g)))))
    x=native.history.nested.checked_x(a.out/parent['field']['member'],parent['field']['x_sha256'],point['node_contract'])
    row=native.history.canonical.physical_rows(model,x,point['degree'])
    ca=np.asarray(row['C_S_mm'])
    compared={}
    for label in ('G3','G5'):
        received=point[label]
        orig=[received['C_mm'],received['S_mm']]
        compared[label]=dict(original_C_S_mm=orig,current_C_S_mm=ca.tolist(),difference_mm=(ca-orig).tolist(),
            original_pose_inf=received['pose_error'],current_pose_inf=float(np.max(np.abs(np.asarray(row['gauge_rows'])))))
    data=dict(script_sha256=entry,coordinate_capture=transport['capture_sha256'],control_source=parent,
              two_physical_rows_recomputed_from_observed_material_arrays=True,
              full_original_two_row_payload_available=False,current_two_row_sha256=native.radial.digest(model.observables),
              reference_H_size_raw_field_x_sha256=parent['field']['x_sha256'],
              reference_field_physical_h_mm=point['h_mm'],current_H_frame_material_h_mm=model.h,
              raw_material_examples=measured,max_abs_control_difference_mm=float(max(max(map(abs,v['C_S_difference_mm'])) for v in measured)),
              max_abs_gauge_row_difference=max(v['maximum_abs_gauge_row_difference'] for v in measured),
              first_loaded_field=compared,new_equilibrium_or_source_energy_integral=False)
    native.radial.save(a.out/'archived_harmonic_control_replay.json',data)
    return data


def prepare(a,plan,docs,tmp,target_h):
    result=native.prepare(a,plan,docs,tmp,target_h)
    observe(a,docs,result[0])
    return result
