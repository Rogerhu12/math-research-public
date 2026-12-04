"""Read the original W1 fields using a private cache named for the signed native grid."""
from copy import copy
import json
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import amplitude_measured_meridian_pair_distributions_4f20805d as reader
from amplitude_measured_meridian_pair_inputs_4f20805d import (
    W1, archives, manifest, native, nested, prior, radial, require,
)


def w1_fields(a,p,tmp):
    src=p['source']
    root,members=manifest(a,src)
    def doc(name):
        return prior.signed(root,name,members[name]['sha256'])
    history=prior.signed(a.base,*p['original_W1_request'])
    require(history['grid_sha256']==p['grid_sha256'],'Changed material registration')
    local=doc('local_result.json')
    state=doc('correction/progress.json')
    actual=local['corrected_field']
    witness=state['sample_witness']
    require(local['complete'] and local['source_stationary_all_rules'] and state['G3_valid'] and
            state['contract']==local['contract'] and state['field']==actual and
            actual['x_sha256']==witness['x_sha256']==members[actual['member']]['npy_raw_payload_sha256']['x.npy']
            and actual['npz_sha256']==members[actual['member']]['sha256'] and witness['sha256']==members[witness['file']]['sha256'],
            'Wrong corrected W1 field or six-jet witness')
    installer=dict(history,producer=src['producer'],producer_source=src['source_sha'],manifest_sha256=src['manifest_sha256'],
            capture_sha256=members['W1_native_material_capture/capture.json']['sha256'])
    a.grid_dir=a.grid_dir/('measured_W1_'+p['grid_sha256'][:16])
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    native.previous.install(a,installer,tmp)
    env=json.loads((a.out/'native_material_environment.json').read_bytes())
    require(env['matched'] and env['cache_sha256']==p['grid_sha256'],'Missing four original native material samples')
    cfg=prior.signed(a.base,*p['W1_scientific_plan'])
    loc=prior.signed(a.base,cfg['locator_plan'],cfg['locator_plan_sha256'])
    old,(_,x),(_,oldobs),even,common=W1.located.restore_fields(a,loc,tmp)
    require(common['K57_x_sha256']==local['actual_parent']==radial.digest(x) and
            common['actual_phase_chart']==doc('identity.json')['source_phase'],'Different actual phase transformation')
    model,y,transfer=W1.enriched.build(old,x,even,np.asarray(cfg['source_knot_target_q']))
    ref=local['representation']
    require(transfer['retained_indices_sha256']==ref['retained_indices_sha256'] and
            transfer['zero_embedded_x_sha256']==ref['zero_embedded_x_sha256'] and
            transfer['positive_knots']==ref['positive_knots'] and model.size==2937,'W1 embedding changed')
    folder,proof=archives.fetch_members(a,src['producer'],[actual['member'],witness['file']],tmp)
    require(proof['receipt_sha256']==src['manifest_sha256'],'Different W1 source archive')
    z=nested.checked_x(folder/actual['member'],actual['x_sha256'],state['contract'])
    W1.corrector.verify_witness(SimpleNamespace(out=folder),state,model,local['control'],z)
    half=copy(even)
    half.u=even.u+np.pi/256
    half.meta=dict(even.meta,u_sha256=radial.digest(half.u),angular_offset_radian=float(np.pi/256))
    rules=doc('identity.json')['source_rules']
    require([even.meta,half.meta]==rules[1:] and local['material_ring_old_nq_nt']==[48,128],
            'Different measured W1 source axes')
    v=dict(xs=(y,z),h=.1,row=local['control'],levels=('K57','W1'),source=[local['actual_parent'],actual['x_sha256']],
           embedded=radial.digest(y),even=(oldobs,local['G5']),combined=(local['actual_K57_combined512'],local['G5_combined512']))
    return model,(even,half),{'H150_h010_a5':v}


if __name__ == '__main__':
    # The common block reader authenticates this entry's SHA when continuing an actual partial read.
    with patch.object(reader.data, 'w1_fields', w1_fields), patch.object(reader, '__file__', __file__):
        reader.main()
