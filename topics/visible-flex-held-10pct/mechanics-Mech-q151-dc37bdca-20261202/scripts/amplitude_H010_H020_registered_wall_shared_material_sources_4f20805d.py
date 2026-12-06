"""Measure only missing same-field work on the registered H.1 or H.2 material chart."""
import time
from unittest.mock import patch

import numpy as np

import amplitude_H020_fixed30_preserved_curve_fields_4f20805d as inputs

shared = inputs.shared
joint, mid, radial, require = shared.joint, shared.mid, shared.radial, shared.require


def evaluate(a,p,old,frame,rule,fields,records,contract):
    tag = 'G'+str(rule.meta['order'])
    ids = tuple(sorted(fields))
    require(ids == inputs.TARGETS, 'Different fixed amplitude control list')
    parts = mid.blocks.spans(rule)
    total = len(parts)
    require(total == (328 if tag == 'G3' else 556), 'Different original source rule')
    n = len(ids)
    sig = shared.half.screen.signature([contract,rule.meta,
        [records[i]['x_sha256'] for i in ids],
        [records[i][tag] for i in ids]])
    path = a.out/'curve_sources'/(tag+'.npz')
    path.parent.mkdir(parents=True,exist_ok=True)
    sums = dict(missing_old_g=np.zeros((n,2985)),added_work=np.zeros((n,60)),
                energy=np.zeros((n,2)),witness=np.zeros(n),
                min_area=np.full(n,np.finfo(float).max),
                midpoint_reconstruction=np.zeros((36,6)),midpoint_replay=np.zeros((36,6)))
    done = 0
    if path.is_file():
        with np.load(path,allow_pickle=False) as saved:
            done = int(saved['done'])
            require(str(saved['contract']) == sig and 0 <= done <= total,
                    'Different shared field source cursor')
            for name,current in sums.items():
                require(saved[name].shape == current.shape and np.isfinite(saved[name]).all(),
                        'Different stored material work: '+name)
                sums[name] = saved[name].copy()
    first = done
    probe = np.zeros(3009)
    probe[[0,1485,2973,2984]] = [.43,-.57,.71,-.91]
    old_fields = {i:np.r_[fields[i]['x'],np.zeros(24)] for i in ids}
    for done,(chart,side,part) in enumerate(parts[first:],first+1):
        if time.monotonic() >= a.deadline:
            mid.checkpoint(path,contract=sig,done=done-1,**sums)
            raise TimeoutError('Stored actual '+tag+' fixed-curve source cursor')
        tile = mid.pieces.ChartBlock(rule,chart,side,part)
        sampler, views = old.canonical.sample,[]
        def capture(*args,**kwargs):
            view = sampler(*args,**kwargs)
            views.append(view)
            return view
        with patch.object(old.canonical,'sample',capture):
            (block,j0,sign), = radial.SplitQuadrature(old,tile,False).blocks()
        require(block.h == p['h_mm'] and p['h_mm'] in (.1,.2) and len(views) == 1 and len(block.basis.extra) == 39,
                'Different own-thickness physical retained material columns')
        v,error,replay,_ = mid.angles.block_columns(old.canonical,views[0],chart,side,frame)
        require(v.shape[0] == 36 and
                max(float(np.max(error)),float(np.max(replay))) <= mid.angles.material.SAMPLER_GATE,
                'Different registered material midpoint jets')
        sums['midpoint_reconstruction'] = np.maximum(sums['midpoint_reconstruction'],error)
        sums['midpoint_replay'] = np.maximum(sums['midpoint_replay'],replay)
        columns = np.concatenate((np.stack(block.basis.extra[15:]),v),axis=0)[:,1:].reshape(60,-1)
        physical_probe = block.basis.apply(probe)[1:].ravel()
        batch = []
        for j,i in enumerate(ids):
            _,force,um,ub,area = mid.forces(block,old_fields[i])
            flat = force.ravel()
            if tag not in fields[i]['gradients']:
                sums['missing_old_g'][j] += block.basis.adj(force)[:2985]
            batch.append(flat)
            if len(batch) == 6 or j+1 == n:
                start = j+1-len(batch)
                sums['added_work'][start:j+1] += np.stack(batch) @ columns.T
                batch.clear()
            sums['energy'][j] += [float(um.sum()),float(ub.sum())]
            sums['witness'][j] += float(physical_probe @ flat)
            sums['min_area'][j] = min(sums['min_area'][j],float(np.min(area/j0)))
        if done%8 == 0 or done == total or time.monotonic() >= a.deadline:
            mid.checkpoint(path,contract=sig,done=done,**sums)
            radial.save(path.with_suffix('.json'),dict(contract=sig,completed_blocks=done,total_blocks=total,
                amplitude_indices=list(ids),retained_gradient_reused=sum(tag in fields[i]['gradients'] for i in ids),
                new_material_directions=60,old_natural_matrix_reassembled=False))
    require(done == total, 'Incomplete actual material work')
    results = {}
    for j,i in enumerate(ids):
        g = fields[i]['gradients'].get(tag,sums['missing_old_g'][j])
        obs = fields[i]['source'][tag]
        require(np.allclose(sums['energy'][j]/1000.,[obs['membrane_J'],obs['bending_J']],rtol=1.e-8,atol=1.e-12)
                and abs(sums['witness'][j]-float(g@probe[:2985])) <= 1.e-8*max(1.,float(np.linalg.norm(g,np.inf)))
                and sums['min_area'][j] > 0
                and abs(sums['min_area'][j]-obs['min_area_ratio']) <= 1.e-8,
                'Original field, original material forces or unchanged energies differ at i'+str(i))
        grad = np.r_[g,sums['added_work'][j]]
        same_field = dict(obs)
        same_field.update(membrane_J=float(sums['energy'][j,0])/1000.,
            bending_J=float(sums['energy'][j,1])/1000.,
            total_J=float(sums['energy'][j].sum())/1000.,
            min_area_ratio=float(sums['min_area'][j]))
        provenance = dict(original_field=records[i]['x_sha256'],original_source=records[i][tag],
            original_source_document=records[i]['original_document'],
            measured_same_field_energies_J={key:same_field[key]
                for key in ('total_J','membrane_J','bending_J')},
            reused_complete_2985_gradient=tag in fields[i]['gradients'],source_rule=rule.meta,
            shared_source_member=str(path.relative_to(a.out)),shared_source_sha256=radial.sha(path),
            completed_blocks=total,gradient_3045_sha256=radial.digest(grad),
            original_strain_peaks_reused_at_the_identical_physical_field=True)
        results[i] = (grad,provenance,same_field)
    radial.save(a.out/'curve_sources'/(tag+'_complete.json'),dict(contract=sig,
                sources={str(i):value[1] for i,value in results.items()}))
    return results
