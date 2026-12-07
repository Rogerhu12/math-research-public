"""Whole-cap continuation from the saved nodal adjoints and the original sixteen-step world."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from whole_disk_parent import Disk, choose_field, geometry, supported_scalar_jet, transform_mask, emit
from capsule_geometry import CapsuleGeometry


def flattened(raw):
    """S(m)=0 for m<=.01; S(m)=1 for m>=.03, with two flat endpoint jets."""
    t = np.clip((raw[:, 0]-.01)/.02, 0, 1)
    value = t**3*(10-15*t+6*t*t)
    derivative = 30*t**2*(1-t)**2/.02
    curvature = 60*t*(1-t)*(1-2*t)/.02**2
    m = derivative[:, None]*raw
    m[:, 0] = value
    for k, (i, j) in enumerate([(1,1),(1,2),(2,2)]):
        m[:,3+k] += curvature*raw[:,i]*raw[:,j]
    return m


def regenerate(w, mask, params):
    import itertools
    from scipy.spatial import cKDTree
    x = w[:, 0]
    tree = cKDTree(x)
    dw = np.zeros_like(w)
    signs = np.array(list(itertools.product([-1., 1.], repeat=3)))
    for row in params:
        c, normal, radius, coefficient = row[:3], row[3:6], row[6], row[7]
        for sc, sn in zip(signs*c, signs*normal):
            ids = np.asarray(tree.query_ball_point(sc, radius), dtype=int)
            if len(ids):
                d = supported_scalar_jet(w[ids], sc, radius, mask[ids])
                dw[ids] += coefficient*d[:,:,None]*sn[None,None]
    return dw


def one(directory, name):
    found = list(directory.rglob(name))
    if len(found) != 1:
        raise ValueError((name,len(found)))
    return found[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('config'); parser.add_argument('retained'); parser.add_argument('output')
    args = parser.parse_args()
    cfg = json.loads(Path(args.config).read_text())
    retained, out = Path(args.retained), Path(args.output)
    out.mkdir(exist_ok=True, parents=True)
    original = json.loads(one(retained,'baseline.json').read_text())
    with np.load(one(retained,cfg['parent_member']),allow_pickle=False) as d:
        w = d['physical_six_normalized'].copy()
        faces = d['F'].astype(np.int64)
        nr, na = d['world_normal'].shape[:2]
        normals = np.vstack([d['world_normal'].reshape(-1,3),[[0.,-1.,0.],[0.,1.,0.]]])
        old_mask = np.concatenate([d['soft_mask_six_global_rows'].reshape(-1,6),d['soft_mask_pole_six'].reshape(2,6)])
        old_mask = transform_mask(old_mask,d['source_chart_transform'])
        trace = np.exp(2j*np.pi*np.ravel(d['material_s'])/float(d['period']))
        diameter = float(d['initial_diameter_epigraph'])
        raw_transform = d['source_chart_transform'].copy()
    mask = flattened(old_mask)
    plateau = np.zeros_like(mask)
    plateau[:,0] = 1.
    saved_areas = [r['reference_area'] for r in original['disks']]
    boundary = np.arange((nr//2)*na,(nr//2+1)*na)
    disks = []
    load, mass = np.zeros((len(w),3)),np.zeros(len(w))
    for k in range(2):
        with np.load(one(retained,f'actual-full-disk-{k}-harmonics-adjoint-and-load.npz')) as d:
            ids = d['material_ids']
            if not np.array_equal(d['boundary_global'],boundary): raise ValueError('Changed material waist')
            disks.append(Disk(ids,faces,boundary,trace,len(w)))
            load[ids] += d['load']; mass[ids] += d['mass']
    kernel = CapsuleGeometry(w, normals,rank_floor=cfg['rank_floor'],support_floor=cfg['support_floor'])
    geom, slack, normals = geometry(kernel,w,diameter,faces,1.)
    if geom['maximum_violation'] > 2e-9 or geom['nonpositive_mesh_faces']:
        raise ValueError('The restored true parent is infeasible')
    def focal(w,n):
        high = 0.
        for j in range(0,len(w),16000):
            x = w[j:j+16000]
            nn = n[j:j+16000]
            a = x[:,1:3]
            g = a @ a.swapaxes(1,2)
            b = np.einsum('nki,ni->nk',x[:,3:6],nn)[:,[0,1,1,2]].reshape(-1,2,2)
            inverse_chol = np.linalg.inv(np.linalg.cholesky(g))
            orthogonal_shape = inverse_chol @ b @ inverse_chol.swapaxes(1,2)
            high = max(high,float(abs(np.linalg.eigvalsh(orthogonal_shape)).max()))
        return dict(maximum_absolute_curvature=high, focal_radius=1/high,
                    required_radius=.1*diameter+.001,diameter=diameter)
    geom.update(focal(w,normals))
    emit('ACTUAL_WHOLE_ALPHA_ZERO',geom)
    current = original['disks']
    summary = dict(reused_baseline=True, original=original, accepted=[],
                   continuous_geometry_certified=False, fixed_metric_completion=False)
    started = time.perf_counter()

    def evaluate(x, keep):
        reports, loads, masses = [], np.zeros_like(load), np.zeros_like(mass)
        for k,disk in enumerate(disks):
            rep, data = disk.evaluate(x,saved_areas[k],cfg['degree'],cfg['moment_weight'],keep)
            reports.append(rep)
            if keep:
                loads[disk.ids] += data['load'];masses[disk.ids] += data['mass']
                np.savez_compressed(out/f'current-whole-disk-{k}-load.npz',
                    material_ids=disk.ids,boundary_global=boundary,**data)
        return reports, loads, masses

    def value(ds):
        return sum(d['objective'] for d in ds)

    for it in range(cfg['maximum_steps']):
        # Physical balls never enter a sampled point where the true material cutoff
        # may vary, or where any exact parent geometric scalar/pencil is nearly active.
        guarded = np.where(old_mask[:,0]<.045, -1., slack)
        safe_cfg = dict(cfg)
        for safe_buffer in cfg['buffer_sequence']:
            safe_cfg['station_buffer'] = safe_buffer
            try:
                direction, params, field = choose_field(w,plateau,mass,load,normals,guarded,safe_cfg)
                break
            except ArithmeticError as error:
                emit('MISSING_WHOLE_SAFE_WORK',dict(step=it,buffer=safe_buffer,error=str(error)))
        else:
            summary['stop'] = 'no work in the guarded soft bases'
            break
        actual = regenerate(w,mask,params)
        discrepancy = float(np.max(np.abs(actual-direction)))
        if discrepancy > 2e-6*max(1.,float(np.abs(actual).max())):
            raise ArithmeticError(('The exact hard-preserving field differs from its selected plateau',discrepancy))
        direction = actual
        field['maximum_six_regeneration_error'] = discrepancy
        field['maximum_true_hard_six'] = float(abs(direction[np.all(old_mask==0,axis=1)]).max(initial=0))
        field['exact_support_cutoff'] = [.01,.03]
        field['support_guard_value'] = .045
        field['buffer'] = safe_cfg['station_buffer']
        pred = float(np.sum(load*direction[:,0]))
        field['actual_full_slope'] = pred
        emit('PLATEAU_GLOBAL_SHAPE_FIELD',dict(iteration=it,**field))
        np.savez_compressed(out/f'physical-field-{it}.npz',parameters=params,
                            normalized_direction=direction,base_positions=w[:,0],diameter=diameter)
        if it == 0:
            eps = cfg['fd_step']
            vp = value(evaluate(w[:,0]+eps*direction[:,0],False)[0])
            vm = value(evaluate(w[:,0]-eps*direction[:,0],False)[0])
            fd = (vp-vm)/(2*eps)
            field['centered_difference']=fd
            field['difference_error']=abs(fd-pred)
            emit('PLATEAU_GLOBAL_FD',dict(derivative=pred,fd=fd,error=abs(fd-pred)))
            if abs(fd-pred)>cfg['fd_absolute']+cfg['fd_relative']*abs(pred):
                raise ArithmeticError(('new complete global difference test',fd,pred))
        trials=[]
        for j in range(cfg['backtracks']):
            step=2.**(-j)
            trial=w+step*direction
            later, later_slack, later_normal=geometry(kernel,trial,diameter,faces,1.)
            rec=dict(step=step,geometry=later)
            if later['maximum_violation']<=2e-9 and later['nonpositive_mesh_faces']==0:
                ds, _, _=evaluate(trial[:,0],False)
                rec['objective']=value(ds)
                if value(ds)<=value(current)+.05*step*pred:
                    later.update(focal(trial,later_normal))
                    current,load,mass=evaluate(trial[:,0],True)
                    w,geom,slack,normals=trial,later,later_slack,later_normal
                    rec['disks']=current
                    rec['accepted']=True
                    trials.append(rec)
                    summary['accepted'].append(dict(field=field,trials=trials))
                    np.savez_compressed(out/'current-exact-field-and-all-physical-two-jets.npz',
                        V=w[:,0],F=faces,physical_six_normalized=w,source_chart_transform=raw_transform,
                        normal=normals,material_boundary=boundary,diameter=diameter)
                    emit('ACCEPTED_WHOLE_PHYSICAL_DISK_STEP',dict(iteration=it,**rec))
                    break
            trials.append(rec)
        else:
            summary['stop']='all trial steps rejected'
            summary['last_trials']=trials
            break
        (out/'continuation-summary.json').write_text(json.dumps(summary))
    summary['seconds']=time.perf_counter()-started
    summary['final']=current
    summary['final_geometry']=geom
    (out/'continuation-summary.json').write_text(json.dumps(summary))
    emit('GLOBAL_REGISTERED_DISK_CONTINUATION',dict(initial=value(original['disks']),last=value(current),
         accepted=len(summary['accepted']),seconds=summary['seconds'],geometry=geom,stop=summary.get('stop')))


if __name__=='__main__':
    main()
