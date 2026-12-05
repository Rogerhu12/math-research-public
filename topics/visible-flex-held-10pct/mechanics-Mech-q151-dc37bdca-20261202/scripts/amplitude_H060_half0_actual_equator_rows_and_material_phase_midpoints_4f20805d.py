"""Replay the native equatorial displacement functionals before the original H.6 midpoint calculation."""
import hashlib
import inspect
import json
from pathlib import Path
import subprocess

import numpy as np

import amplitude_H060_fixed_half0_measured_exterior_peak_and_phase_midpoints_4f20805d as previous

require = previous.require
radial = previous.radial


def read_record(a, spec):
    file = a.base / spec['path']
    if file.is_file():
        data = file.read_bytes()
    else:
        commit = spec['ref']
        probe = subprocess.run(['git', 'cat-file', '-e', commit+'^{commit}'], cwd=a.base,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if probe.returncode:
            from archive_restore_diagnostics_4f20805d import git_transfer
            git_transfer(a.base, 'fetch', '--filter=blob:none', '--depth=1', '--no-tags', 'origin', commit)
        data = subprocess.check_output(['git','show',commit+':./'+spec['path']], cwd=a.base)
    require(len(data)==spec['bytes'] and hashlib.sha256(data).hexdigest()==spec['sha256'],
            'Different archived equator record '+spec['path'])
    return json.loads(data)


def physical_rows(shell):
    """Contract the two native equatorial position rings directly for every physical coefficient."""
    ids = np.asarray(shell.rings, dtype=int)
    u = np.asarray(shell.grid.u, dtype=np.longdouble)
    require(ids.shape==(2,) and set(shell.grid.side[ids])=={-1,1} and
            shell.basis.size==2970 and len(shell.basis.extra)==39 and shell.size==3009,
            'Changed equator support or physical coefficient layout')
    B = np.asarray(shell.basis.B[0][ids], dtype=np.longdouble)
    H = np.asarray(shell.basis.H[0], dtype=np.longdouble)
    er = np.column_stack((np.cos(u), np.sin(u), np.zeros_like(u)))
    rows, offsets = [], []
    for trig in (np.cos,np.sin):
        forces = er * (2*trig(2*u)/(len(ids)*len(u)))[:,None]
        angular = H.T @ forces
        bulk = B.sum(axis=0)[:,:,None] * angular[:,None,:]
        extra = [np.sum(np.asarray(v[0,ids],dtype=np.longdouble)*forces) for v in shell.basis.extra]
        rows.append(np.r_[bulk.ravel(),extra])
        offsets.append(np.sum(np.asarray(shell.grid.y0[0,ids],dtype=np.longdouble)*forces))
    return np.asarray(rows,dtype=float),np.asarray(offsets,dtype=float)


def measured_equator(a, p, shell, identity):
    proof = {k:read_record(a,v) for k,v in p['row_replay_sources'].items()}
    producer = proof['failed_manifest']
    require(producer['case']=='H060-half0-actual-exterior-peak-and-36-source-midpoints' and
            producer['solver_step']=='failure' and
            producer['script_sha256']==radial.sha(Path(previous.__file__)) and
            producer['outputs']['incomplete.json']['sha256']==p['row_replay_sources']['failure']['sha256'] and
            not any(n.startswith(('sources/','correction/')) for n in producer['outputs']),
            'Different previous execution or existing material increments')
    old = proof['old_stage']
    failed = proof['failed_stage']
    current = json.loads((a.out/'archived_frame_replay.json').read_bytes())
    old_view = proof['old_frame']
    views = [proof['failed_frame'],json.loads((a.out/'explicit_native_coordinate_frame.json').read_bytes())]
    require(proof['failure']['kind']=='ValueError' and
            proof['failure']['reason']=='Different reference frame, source cells, or quadrature weights' and
            identity['source']['native_harmonic_rows']==old['stages']['canonical_39']['physical_harmonics_sha256'],
            'Different source of the original midpoint rows')
    for stage in (old,failed,current):
        require(stage['target_h_mm']==.6 and stage['all_original_natural_component_and_whitening_gates_returned'] and
                stage['independent_native_and_source_audit']['passed'] and
                stage['current_restorer_sha256']==old['current_restorer_sha256'] and
                stage['transport']['archive_raw_members_checked']==53 and
                all(stage['transport'][k]==old['transport'][k] for k in
                    ('producer','manifest_sha256','capture_sha256','npz_sha256','grid_sha256')) and
                stage['stages']['canonical_39']['installed_gauge_sha256']==radial.digest(shell.gauge),
                'Different native material arrays, gauge, or receiving model')
    rows,offset = physical_rows(shell)
    error = float(np.max(np.abs(rows-shell.observables)))
    offset_error = float(np.max(np.abs(offset-shell.natural_observables)))
    degrees = list(range(0,181,5))
    seed_error = []
    for view in views:
        require(view['complete_raw_labels_deg']==old_view['complete_raw_labels_deg']==degrees and
                all(view[k]==old_view[k] for k in ('bulk_columns','geometry_contract','fixed_chart_sha256',
                    'frozen_parameter')) and
                len(view['actual_native_seed_controls'])==len(old_view['actual_native_seed_controls'])==37,
                'Different physical displacement or seed-control chart')
        changes = []
        for new, prior in zip(view['actual_native_seed_controls'],old_view['actual_native_seed_controls'],strict=True):
            degree = prior['degree']
            require(new['degree']==degree, 'Different physical seed phase')
            rotated = np.deg2rad(2*degree)
            rotate = np.array([[np.cos(rotated),np.sin(rotated)],[-np.sin(rotated),np.cos(rotated)]])
            observed = rotate @ (offset + rows @ shell.phase_seed(degree))
            changes.append(max(np.max(np.abs(observed-np.asarray(prior['C_S_mm']))),
                               np.max(np.abs(np.asarray(new['C_S_mm'])-prior['C_S_mm'])),
                               np.max(np.abs(np.asarray(new['gauge_rows'])-prior['gauge_rows']))))
        seed_error.append(float(max(changes)))
    evidence = dict(original_native_rows_sha256=identity['source']['native_harmonic_rows'],
        earlier_full_rows_sha256=failed['stages']['canonical_39']['physical_harmonics_sha256'],
        current_rows_sha256=radial.digest(shell.observables),direct_rows_sha256=radial.digest(rows),
        original_native_arrays_sha256=old['transport']['npz_sha256'],physical_shape=list(rows.shape),
        native_rings=shell.rings.tolist(),equator_q_mm=shell.grid.q[shell.rings].tolist(),
        independent_two_row_max_error=error,independent_offset_max_error_mm=offset_error,
        source_native_arrays_count=53,maximum_registered_seed_error_by_run=seed_error,registered_seed_angles=degrees,
        native_reference_sha256=radial.digest(shell._reference),gauge_sha256=radial.digest(shell.gauge),
        geometric_row_gate=1.e-8)
    radial.save(a.out/'physical_equator_rows_at_material_midpoints.json',evidence)
    require(max(error,offset_error,*seed_error)<evidence['geometric_row_gate'],
            'The physical equator on the actual native rings differs')
    return True


def phase_frame(a,p,tmp,model,rules):
    # Preserve the original natural/source/cardinality, eight-row and six-jet checks.
    text = inspect.getsource(previous.phase_frame)
    for old,new in [
        ('def phase_frame(', 'def measured_frame('),
        ("own['source']['native_harmonic_rows']==radial.digest(model.canonical.observables)",
         'measured_equator(a,p,model.canonical,own)')]:
        require(text.count(old)==1, 'Different original midpoint control replay')
        text=text.replace(old,new)
    namespace=dict(previous.phase_frame.__globals__,measured_equator=measured_equator)
    exec(compile(text,previous.__file__,'exec'),namespace)
    return namespace['measured_frame'](a,p,tmp,model,rules)


if __name__=='__main__':
    bind = previous.native.bind
    resume = bind(previous.resume,__file__=__file__)
    run = bind(previous.work,phase_frame=phase_frame,resume=resume)
    bind(previous.held.joint.main,run=run)()
