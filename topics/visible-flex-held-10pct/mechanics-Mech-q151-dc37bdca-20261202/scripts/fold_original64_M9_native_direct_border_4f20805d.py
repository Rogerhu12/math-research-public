"""Complete the K65/M9 native natural matrix on the original 64-ring grid."""
import json
from pathlib import Path

import numpy as np

import amplitude_multithickness_registered_sweeps_4f20805d as saved
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
import fold_original48_M9_native_component_border_4f20805d as columns
import fold_original64_actual_M7_center_inputs_4f20805d as inputs
import fold_source_checkpoint_4f20805d as cp

require = inputs.require


def reference(a,old,model,p,tmp):
    old_H, old_audit, old_error = inputs.natural(a,p,tmp,old)
    old._reference = old_H
    ids = model.angular_parent_indices
    raw = cp.grid_identity(model)
    same = old_audit['native_grid'] == raw
    require(old.size == len(ids) == 2940 and model.size == 3720 and model.h == a.fold_plan['seed_h_mm'],
            'Different angular spaces or reference thickness')
    new = np.setdiff1d(np.arange(model.size),ids) if same else np.arange(model.size)
    identity = nested.signature(dict(source=radial.sha(Path(__file__)), h_mm=model.h, raw_grid=raw,
        parent_matrix=p['existing_H0']['matrix_sha256'], retained=radial.digest(ids)))
    completed = saved.take_metric(a.out,identity,model.size)
    if completed is None:
        folder = a.out/'reference_matrices'/(identity+'-columns')
        folder.mkdir(parents=True,exist_ok=True)
        pointer = folder/'cursor.json'
        start, previous = 0, None
        shape = (model.size,len(new))
        if pointer.exists():
            c = json.loads(pointer.read_bytes())
            previous = folder/c['part']
            start = c['done']
            require(c['identity'] == identity and 0 <= start <= len(model.grid.q) and start % 2 == 0 and
                    radial.sha(previous) == c['sha256'],'Different native angular column prefix')
            with np.load(previous,allow_pickle=False) as z:
                gm, gb = z['membrane'], z['bending']
            require(gm.shape == gb.shape == shape and gm.dtype == gb.dtype == np.float64 and
                    np.isfinite(gm).all() and np.isfinite(gb).all(),'Invalid native angular column prefix')
        else:
            gm, gb = np.zeros(shape), np.zeros(shape)
        def checkpoint(done,mem,bend):
            nonlocal previous
            dest = folder/(str(done)+'.npz')
            if dest == previous:
                return
            saved.write_npz(dest,membrane=mem,bending=bend)
            cp.atomic_json(pointer,dict(identity=identity,done=done,part=dest.name,sha256=radial.sha(dest)))
            if previous is not None:
                previous.unlink(missing_ok=True)
            previous = dest
        if start < len(model.grid.q):
            columns.accumulate_columns(a.deadline,model,start,new,gm,gb,checkpoint)
        block = model.h*gm + model.h**3*gb
        del gm, gb
        if same:
            H = np.empty((model.size,model.size))
            H[np.ix_(ids,ids)] = old_H
            H[:,new] = block
            H[np.ix_(new,ids)] = block[ids,:].T
            H[np.ix_(new,new)] = .5*(block[new,:]+block[new,:].T)
            require(np.array_equal(H[np.ix_(ids,ids)],old_H),'The retained direct reference changed')
        else:
            H = .5*(block+block.T)
        del block
        audit = dict(identity=identity,raw_native_grid=raw,retained_original_grid=same,reference_h_mm=model.h,
            old_direct_sha256=p['existing_H0']['matrix_sha256'],completed_native_rows=len(model.grid.q),
            resumed_from_row=start,accumulated_columns=len(new))
        saved.retain_metric(a.out,identity,{'direct':H},audit)
    else:
        matrices, audit = completed
        H = matrices['direct']
    require(audit['raw_native_grid'] == raw and audit['completed_native_rows'] == len(model.grid.q) and
            np.isfinite(H).all() and np.array_equal(H,H.T),'Different completed native reference')
    probes = cp.reference_probes(model.size)
    action = model.hessian_action(np.zeros(model.size))
    error = cp.max_relative(H@probes,np.column_stack([action(v) for v in probes.T]))
    require(error <= 1e-8,'The new native matrix failed its independent actions')
    return H, dict(audit,new_reference_probe_relative=error,original_M7_probe_relative=old_error,
        M9_reference_sha256=radial.digest(H),index='reference_matrices/'+identity+'/index.json')
