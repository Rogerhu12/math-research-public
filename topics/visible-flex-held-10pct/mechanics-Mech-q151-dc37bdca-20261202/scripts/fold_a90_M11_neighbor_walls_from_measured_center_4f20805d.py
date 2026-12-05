"""Measure the two neighboring positive walls from the actual 90-degree M11 fold."""
import inspect
import json
from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile

import numpy as np

import fold_a90_M11_actual_shared_section_coupled_fold_4f20805d as measured
import fold_a90_measured_neighbor_wall_sides_4f20805d as side

original, center, branch, radial, require = (measured.original, measured.center, measured.branch,
                                             measured.radial, measured.require)


def extract(z, folder, name, sha):
    relative = Path(name)
    require(not relative.is_absolute() and '..' not in relative.parts, 'Invalid registered archive member')
    dest = folder / relative
    if dest.is_file() and radial.sha(dest) == sha:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    with z.open(relative.as_posix()) as src, dest.open('wb') as output:
        shutil.copyfileobj(src, output, 4 * 1024 * 1024)
    require(radial.sha(dest) == sha, 'Different registered material or state '+relative.as_posix())
    return dest


def read_center_archive(a, tmp, formal, inherited):
    registration = formal['inputs']['source']
    specs = formal['inputs']['sources']
    archive = tmp / 'M11_actual_fold.zip'
    local = tmp / 'measured_center'
    side.reader.archived.archive_download(registration, archive)
    cur = formal['centers']['G5']
    state_name = Path(cur['member'])
    index_name = state_name.parent / 'blocks/full_section/index.json'
    (natural,) = inherited['reference_matrices']
    require(natural['dimension'] == 4524 and natural['matrix_sha256'] == inherited['coordinate_arrays']['natural_sha256']
            and natural['audit']['reference_h_mm'] == .024, 'Different measured natural reference')
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Repeated source archive member')
        report_path = extract(z, local, 'connected_fold.json', specs['fold']['sha256'])
        report = json.loads(report_path.read_bytes())
        require(report['status'] == 'two_source_local_fold_candidates' and report['source_G3_G5_at_same_h_C']
                and report['physical_dimensions'] == 4524 and report['fixed_C_S_dimensions'] == 4516
                and report['local_fold_h_mm'] == formal['local_M11_fold_h_mm'] == cur['h_mm'],
                'Different 90 degree M11 center')
        for tag in ('G3','G5'):
            point = formal['centers'][tag]
            m = report['measured_centers'][tag]
            require(m['npz_sha256'] == point['state'] and m['state'] == point['member']
                    and m['x_sha256'] == point['x'] and m['h_mm'] == point['h_mm']
                    and m['C_mm'] == point['C_mm'] and m['full_tangent'] == point['full_tangent']
                    and m['physical_rank']['fold_rank_resolved'] and m['fixed_lambda_min'] > 0,
                    'Different measured fixed-section state or response')
        natural_path = extract(z, a.out, natural['member'], natural['sha256'])
        parts = json.loads(natural_path.read_bytes())['matrices'][natural['label']]['upper_parts']
        require(len(parts) == natural['upper_parts'], 'Incomplete natural matrix')
        for part in parts:
            extract(z, a.out, Path(natural['member']).parent / part['file'], part['sha256'])
        for key in ('index','data'):
            row = inherited['coordinate_arrays'][key]
            extract(z, a.out, row['member'], row['sha256'])
        state_path = extract(z, local, state_name, cur['state'])
        index = extract(z, local, index_name, specs['G5_full']['sha256'])
        contents = json.loads(index.read_bytes())
        require(contents['completed'] == contents['total'] == cur['full_section']['completed_blocks'] == 556
                and contents['contract_sha256'] == cur['full_section']['contract_sha256']
                and specs['G5_full']['sha256'] == cur['full_section']['index_sha256']
                and set(contents['members']) == {'H','force','force_bend','totals','strain','probe_fd'},
                'Different original current-field tangent')
        for parts in contents['members'].values():
            for part in parts:
                require(part['file'] == part['sha256']+'.npz', 'Unregistered material shard')
                extract(z, local, index_name.parent / part['file'], part['sha256'])
    archive.unlink()
    return report, state_path, index


def frame(a, p, tmp):
    tmp = Path(tmp)
    formal = measured.verified(a, p['measured_fold'])
    source_request = measured.verified(a, p['actual_center_request'])
    reg = measured.verified(a, source_request['archive_registration'])
    parent_request = measured.verified(a, reg['producer_request'])
    inherited = measured.verified(a, source_request['observed_original'])
    identity = branch.nested.signature([reg['producer_request'][1], reg['producer_entry'][1],
                                        parent_request['pair'], parent_request['middle_G5_checkpoint']])
    require(inherited['physical_contract'] == identity and inherited['archive_sha256'] == reg['archive_sha256']
            and all(radial.sha(a.base / name) == sha for request in (source_request,parent_request)
                    for name,sha in request['operators'].items())
            and radial.sha(Path(original.previous.__file__)) == reg['producer_entry'][1]
            and formal['common_middle_G5'] == source_request['seed_state']
            and formal['centers']['G3']['state'] == formal['centers']['G5']['parent']['state_sha256']
            and formal['centers']['G5']['state'] == p['parent_state_sha256'],
            'Different physical source, original coordinates or M11 starting branch')
    raw_report, state_path, index = read_center_archive(a, tmp, formal, inherited)
    with tempfile.TemporaryDirectory(dir=tmp) as folder:
        oldsetup,_ = center.frame(a, parent_request, Path(folder))
    ref_id = branch.nested.signature(dict(run=identity,role='native_M11_plus24',h_mm=oldsetup[0].h,
        original=radial.digest(oldsetup[0]._reference),keep=inherited['native_source']['retained_indices_sha256'],
        add=radial.digest(np.arange(19*65*3,23*65*3))))
    expected_ref = str(Path('reference_matrices')/ref_id/'index.json')
    expected_coord = str(Path('reference_matrices')/identity/'M11_physical_coordinates.json')
    require(inherited['reference_matrices'][0]['member'] == expected_ref
            and inherited['coordinate_arrays']['index']['member'] == expected_coord,
            'The original natural reference or coordinate arrays use another identity')
    setup, kept, added, registration = original.space.build(a, identity, oldsetup)
    del oldsetup
    model, off, A, L, D, raw, rules = setup
    native = inherited['native_source']
    require(model.size == 4524 and D.shape == (4524,4516) and L.shape == (4524,2) and len(added) == 780
            and radial.digest(D) == native['fixed_basis_sha256'] and radial.digest(L) == native['lift_sha256']
            and radial.digest(model._reference) == inherited['coordinate_arrays']['natural_sha256']
            and registration['whitening_infinity'] == a.reference_whitening_error < 1e-5,
            'Different source coordinate frame, radial lift or whitening error')
    cur = formal['centers']['G5']
    x, meta, evidence = center.cp.load_state(state_path,cur['state'],center.fold.SCHEMA,a.plan_sha)
    center.fold.trusted_parent(meta)
    require(meta['profile_contract'] == raw_report['contract'] and meta['mode'] == 'section'
            and meta['K'] == 65 and meta['M'] == 11 and meta['angle_deg'] == 90
            and meta['h_mm'] == cur['h_mm'] and meta['C_mm'] == cur['C_mm'] and meta['order'] == 5
            and meta['source_sha256'] == a.source_kernels and meta['axes'] == rules[5].meta
            and meta['x_sha256'] == cur['x'] == radial.digest(x) and meta['parent'] == cur['parent']
            and meta['fixed_section_D_sha256'] == radial.digest(D)
            and meta['one_mm_radial_lift_sha256'] == radial.digest(L[:,0]),
            'Different actual center, material rule, or fixed C/S controls')
    center.fold.wall(model, cur['h_mm'])
    witness = branch.inputs.physical_witness(model,x,dict(m=meta,e=evidence),
                                              model._reference @ center.cp.reference_probes(model.size))
    src = formal['inputs']['source']
    member = '/'.join([str(src['run_id']),src['archive_name'],cur['member']])
    state = dict(x=x, m=meta, sha=cur['state'], member=member)
    w, vh, audit = measured.responses(index, state, setup)
    require(audit['H_sha256'] == cur['full_tangent']['H_sha256'], 'Different restored Cartesian tangent')
    parent = dict(producer=src, centers=formal['centers'],
                  local_source_linear_h_envelope_mm=formal['local_source_linear_h_envelope_mm'])
    details = dict(original_field=witness, original_native_reference=registration,
                   center_G5_state=cur['state'], center_full_section=cur['full_section'],
                   source_tangent=audit, original_G5_tangent_reassembled=False)
    a.recovered_M11_wall_parent = parent,state,(w,vh),details
    return setup,dict(reference_sha256=inherited['coordinate_arrays']['natural_sha256'])


def recover_center(a, p, tmp, setup):
    result = a.recovered_M11_wall_parent
    del a.recovered_M11_wall_parent
    return result


def main():
    source = inspect.getsource(side.run)
    changes = [('setup, reg = center.frame(a,p,tmp)','setup, reg = frame(a,p,tmp)'),
               ('K=65, M=9, angle_deg=90','K=65, M=11, angle_deg=90'),
               ('branch.bound(roots.make_section_solver,adequate_section_read=center.section_read)()',
                'measured.make_solver()')]
    for old,new in changes:
        require(source.count(old) == 1, 'Changed neighbor-wall continuation interface')
        source = source.replace(old,new)
    scope = dict(side.run.__globals__, __file__=__file__, frame=frame, recover_center=recover_center, measured=measured)
    exec(compile(source,__file__+'::measured_M11_wall','exec'),scope)
    branch.bound(branch.main,__file__=__file__,run=scope['run'])()


if __name__=='__main__':
    main()
