"""Restore the H010 raw natural midpoint blocks and remeasure the constraints of the 4035-column field."""
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np

import amplitude_H010_actual_low30_combined_shoulder_and_phase_response_4f20805d as original

source = original.src
border = source.saved_mid
shared = source.shared
radial, require = source.radial, source.require
translate = original.phase.translated
bind = original.retained.low.native.bind
ORIGINAL_PREPARE = source.prepare
CHART = ('original_coordinate_indices', 'joint_rows_sha256', 'raw_extra_rows_sha256',
         'canonical_centers_sha256', 'transformation_sha256', 'angular_values_deg')
MATERIAL = CHART[3:]


def matrix_from_original(a, spec, tmp, rules, chart, current_frame, stored_rows, old, little, small, midpoint_rows, selected, correction):
    identity = border.inputs.document(a, spec['own_completed_natural_border']['identity'])
    historical = identity['field_and_midpoint_chart']
    physical = a.replay
    original_rings = border.inputs.document(a, physical['original_ring_receipt'])
    rings = json.loads((a.out / 'midpoint_joint_equator.json').read_bytes())
    J = np.vstack((little.gauge, little.observables))
    large = np.vstack((old.gauge, old.observables))
    smallmap = np.r_[small, np.arange(3711,3735)]
    small_rows, reconstruction, independent, _ = shared.mid.angles.native_rows(little.canonical, current_frame)
    record = dict(actual={k:chart[k] for k in CHART}, original={k:historical[k] for k in CHART},
                  equal={k:historical[k]==chart[k] for k in CHART}, physical_source=physical,
                  current_chart=chart, archived_midpoint_rows_sha256=radial.digest(stored_rows),
                  original_six_pose_and_equator_rows_on_small_basis=radial.digest(large[:,smallmap]),
                  retained_row_difference_inf=float(np.max(np.abs(large[:,smallmap]-J))),
                  small_to_archived_rows_inf=float(np.max(np.abs(small_rows-stored_rows))),
                  large_to_archived_rows_inf=float(np.max(np.abs(midpoint_rows-stored_rows))),
                  current_feasible_inf=float(np.max(np.abs(J[:,selected]@correction+small_rows))),
                  original_rings=original_rings, current_rings=rings,
                  reconstruction_max_by_jet=np.max(reconstruction,axis=0).tolist(),
                  independent_max_by_jet=np.max(independent,axis=0).tolist())
    radial.save(a.out/'original_border_chart_comparison.json',record)
    require(all(record['equal'][k] for k in MATERIAL) and
            chart['joint_rows_sha256']==radial.digest(J) and chart['raw_extra_rows_sha256']==radial.digest(small_rows) and
            current_frame['rank']==36 and stored_rows.shape==midpoint_rows.shape==small_rows.shape==(8,36) and
            max(record['small_to_archived_rows_inf'],record['large_to_archived_rows_inf'],record['current_feasible_inf'])<1e-8 and
            np.max(independent)<=shared.mid.angles.material.SAMPLER_GATE,
            'Different signed material coordinates, physical midpoint rows or current feasible directions')
    require(all(rings[k]==original_rings[k] for k in ('h_mm','source_arrays','seed_degrees','original_stage','original_native_frame'))
            and rings['source_arrays']==53 and rings['seed_degrees']==list(range(0,181,5)) and
            all(max(r[k] for k in ('maximum_row_error','maximum_offset_error','maximum_seed_error'))<1e-8
                for r in (rings,original_rings)),
            'Different original geometry, measured physical ring or seed response')
    # These are unconstrained material B and Q. Both sets of current projected columns are formed afterwards.
    old_keys = "('original_coordinate_indices','joint_rows_sha256','raw_extra_rows_sha256',\n                 'canonical_centers_sha256','transformation_sha256','angular_values_deg')"
    read = translate(border.original_border, [(old_keys, 'material_keys')], material_keys=MATERIAL)
    return read(a,spec,tmp,rules,chart)


def prepare(a, p, tmp):
    saved = {}
    original_data = shared.mid.frame_data
    def archive_frame(model, folder, contract):
        require((folder/'native_chart.npz').is_file(), 'The signed numeric midpoint chart is absent')
        data = original_data(model,folder,contract)
        saved['rows'] = data[1].copy()
        return data
    def read(a,spec,tmp,rules,chart,frame,old,little,small,rows,selected,correction):
        return matrix_from_original(a,spec,tmp,rules,chart,frame,saved['rows'],old,little,small,rows,selected,correction)
    joined_prepare = translate(ORIGINAL_PREPARE, [
        ('frame,_,_,fr=shared.measure.frame','frame,selected,correction,fr=shared.measure.frame'),
        ('BQ=saved_mid.original_border(a,spec,tmp,rules,fr)',
         'BQ=read_saved(a,spec,tmp,rules,fr,frame,old,little,small,rows,selected,correction)')], read_saved=read)
    with patch.object(shared.mid,'frame_data',archive_frame):
        return joined_prepare(a,p,tmp)


def work(a,p,tmp):
    a.replay = p['original_border_readback']
    failure = border.inputs.document(a,a.replay['first_failure'])
    prior = source.get_plan(a,a.replay['physical_plan'])
    require(failure==dict(exception='ValueError',parameter_sha256=a.replay['physical_plan'][1],
                         reason='Different original H010 natural matrix, physical chart or source rules') and
            all(k in p and p[k]==v for k,v in prior.items() if k!='operators') and
            all(p['operators'].get(k)==v for k,v in prior['operators'].items()),
            'Different original 4035-field request or preceding stop')
    restore = bind(original.restore,__file__=__file__)
    final = bind(original.final,__file__=__file__,restore=restore)
    with patch.object(source,'prepare',prepare):
        return bind(original.work,final=final)(a,p,tmp)



if __name__=='__main__':
    bind(original.retained.event.main,work=work,__file__=__file__)()
