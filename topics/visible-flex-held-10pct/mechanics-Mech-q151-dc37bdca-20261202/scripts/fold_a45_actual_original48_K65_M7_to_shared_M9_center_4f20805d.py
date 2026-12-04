"""Continue the 45-degree physical center with the completed 48-ring K65/M9 native components."""
from copy import copy
from types import SimpleNamespace
import numpy as np
import fold_a60_original48_actual_M7_to_M9_center_4f20805d as previous
import fold_original48_K81_M9_double_subspace_reference_4f20805d as inputs
import fold_actual_wall_angular_first_variation_4f20805d as signed

radial, cp, require, bound = previous.radial, previous.cp, previous.require, previous.border.bound


def reference(a,old,model,p,tmp):
    spec = p['existing_K65_M9']
    components, audit, transfer = inputs.load_metric(a,spec['source'],spec,3720,tmp)
    m = transfer['shared_native_reference']
    require(model.size==3720 and old.size==2940 and model.K==65 and model.M==9 and a.angle==45 and
            audit['source_K']==65 and audit['source_M']==9 and audit['done']==len(model.grid.q) and
            m['native_component_index']=='reference_matrices/'+spec['identity']+'/index.json' and
            set(components)==set(spec['component_sha256'])=={'membrane_per_h','bending_per_h3'} and
            all(radial.digest(v)==spec['component_sha256'][k] for k,v in components.items()),
            'Different complete K65/M9 physical reference')
    probes=cp.reference_probes(model.size)
    observed={}
    for k,(cm,cb) in [('membrane_per_h',(model.Cm/model.h,0.)),('bending_per_h3',(0.,model.Cb/model.h**3))]:
        proxy=copy(model)
        proxy.Cm,proxy.Cb=cm,cb
        ev=proxy.hessian_action(np.zeros(model.size))
        observed[k]=cp.max_relative(components[k]@probes,np.column_stack([ev(v) for v in probes.T]))
    H=model.h*components['membrane_per_h']+model.h**3*components['bending_per_h3']
    del components
    op=model.hessian_action(np.zeros(model.size))
    observed['combined']=cp.max_relative(H@probes,np.column_stack([op(v) for v in probes.T]))
    require(max(observed.values())<=1e-8 and np.array_equal(H,H.T) and np.isfinite(H).all(),
            'Current natural actions do not reproduce both recovered material components')
    idx=model.angular_parent_indices
    old._reference=H[np.ix_(idx,idx)].copy()
    return H,dict(upstream=spec,registered_reference_h_mm=model.h,component_action_relative=observed,
                  native_grid_bytes_equal=audit['raw_native_grid']==cp.grid_identity(model),
                  native_rows=464,new_native_matrix_assemblies=0,H0_sha256=radial.digest(H),
                  natural_matrix_for_normalization_only=True)


def run(a,p,tmp):
    _, digest=signed.header(a,p['parent'])
    measured=dict(p,parent=dict(p['parent'],receipt_sha256=digest))
    models=bound(previous.models,components=SimpleNamespace(reference=reference))
    bound(previous.run,__file__=__file__,models=models)(a,measured,tmp)


if __name__=='__main__':
    bound(previous.main,__file__=__file__,run=run)()
