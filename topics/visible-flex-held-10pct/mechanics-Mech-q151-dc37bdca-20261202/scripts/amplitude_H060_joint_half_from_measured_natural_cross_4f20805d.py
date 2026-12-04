"""Resume five H.6 half-amplitude corrections after the complete 328-block natural cross measurement."""
import json
from pathlib import Path
import numpy as np
import amplitude_H060_five_half_fields_from_signed_material_frame_4f20805d as measured
import amplitude_half_material_reconstructed_cross_4f20805d as cross

native,joint,radial,require=measured.archived,measured.joint,measured.radial,measured.require


def run(a,p,tmp):
    for path,value in p['new_sources'].items():
        require(radial.sha(a.base/path)==value,'Different source recovery implementation '+path)
    identity,arrays,proof=cross.get_border(a,p['actual_cross'],tmp)
    target_rules=identity['inputs']['source_rules']
    require(len(target_rules)==2 and [x['order'] for x in target_rules]==[3,5],
            'Different measured source rule pair')
    def build(old,can):
        return cross.build(a,old,can)
    def reference(a,shell,solver,rule,space_id):
        # This function is called after original or replayed pointwise gradients were signed
        # and all legacy fields were zero-embedded in the new coordinate convention.
        live=json.loads((a.out/'joint_identity.json').read_bytes())
        common=('old_H','canonical_H','source_work','old_field_shas','source_rules','chart')
        require(live['contract']==space_id and
                all(live['inputs'][k]==identity['inputs'][k] for k in common) and
                live['registration']['selected_indices']==list(range(15,39)),
                'Wrong original field group, dictionary or source axes')
        H,H25,record=cross.baseline(shell,identity,arrays,rule)
        record.update(source_archive=p['actual_cross']['producer'],manifest_sha256=proof['receipt_sha256'],
                      original_joint_contract=identity['contract'],new_joint_contract=space_id,
                      measured_25th_geometric_pivot=identity['registration']['canonical_residual_pivots'][24],
                      new_cross_shape=[15,24],original_measured_cross_shape=[15,25])
        folder=a.out/'natural_cross'/'reconstruction_replay'
        folder.mkdir(parents=True,exist_ok=True)
        geometry=shell.legacy._geom
        rules=[rule,radial.RadialRule(geometry,5,128,32)]
        require([r.meta for r in rules]==target_rules,'The independently verified G3 or G5 layout changed')
        record['direct_reconstruction']=cross.physical_replay(a,shell,rules,folder,space_id)
        return cross.normalize(a,shell,solver,H,H25,record)
    union=native.proxy(joint.union,build=build)
    metric=native.proxy(joint.metric,reference=reference)
    run_joint=native.bind(joint.run,union=union,metric=metric)
    native.bind(measured.run,joint=native.proxy(joint,run=run_joint))(a,p,tmp)


if __name__=='__main__':
    import py_compile
    for source in (__file__,cross.__file__):
        py_compile.compile(source,doraise=True)
    native.bind(joint.main,run=run)()
