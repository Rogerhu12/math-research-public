"""Continue the measured 60-degree saddle in the archived .028-mm affine coordinates."""
import json
import os
import shutil
from pathlib import Path
from unittest.mock import patch

import numpy as np

import fold_a60_M11_saddle_from_the_second_108_block_source_and_original_minimum_4f20805d as previous

archive = previous.physical.archive
frame = archive.frame
original_work_and_frame = archive.work_and_frame
branch, radial, require = previous.branch, previous.radial, previous.require


def install_file(source, destination):
    if destination.exists() and radial.sha(destination) == radial.sha(source):
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    staged = destination.with_suffix(destination.suffix + '.original')
    staged.unlink(missing_ok=True)
    try:
        os.link(source, staged)
    except OSError:
        shutil.copyfile(source, staged)
    staged.replace(destination)


def recover_frame(a, p, tmp):
    formal = archive.checked(a, p['added_work'])
    coords = formal['coordinate_contract']
    specs = formal['inputs']['sources']
    source = tmp/'original-236-frame'
    source.mkdir(exist_ok=True)
    native_path = Path(specs['natural']['path'].split('/output/',1)[1])
    coordinate_path = Path(specs['coordinates']['path'].split('/output/',1)[1])
    require(native_path.parent.parent == Path('reference_matrices') and native_path.name == 'index.json' and
            coordinate_path.parent == Path('reference_matrices')/coords['identity'],
            'Different original reference paths')
    diagnostic = a.out/'actual_native_frame_replay.json'
    def original_border(options, identity, old, model, kept, added):
        require(options is a and identity == coords['identity'] and (old.size, model.size, len(added)) == (3745,4525,780)
                and old.h == .028 and kept[-1] == 4524, 'Different 60 degree natural model')
        frame.fold.wall(model,.028)
        natural = source/native_path
        coordinate = source/coordinate_path
        data = coordinate.with_suffix('.npz')
        require(radial.sha(natural) == specs['natural']['sha256'] and
                radial.sha(coordinate) == specs['coordinates']['sha256'] and
                radial.sha(data) == coords['coordinate_npz'], 'Different original matrix or coordinate file')
        index = json.loads(natural.read_bytes())
        reg = json.loads(coordinate.read_bytes())
        matrix = index['matrices']['direct']
        require((index['identity'],matrix['dimension'],matrix['matrix_sha256']) ==
                (native_path.parent.name,4525,coords['natural_sha256']) and
                (reg['contract'],reg['sha256'],reg['natural_sha256']) ==
                (identity,coords['coordinate_npz'],coords['natural_sha256']), 'Different original natural registration')
        saved = branch.sweeps.take_metric(source,index['identity'],4525)
        require(saved is not None, 'Original 4525 matrix is incomplete')
        H, info = saved[0]['direct'], saved[1]
        kept_H = H[np.ix_(kept,kept)]
        held = radial.digest(kept_H)
        live = radial.digest(old._reference)
        audit = dict(identity=identity, native_index_sha256=specs['natural']['sha256'],
                     measured_full=coords['natural_sha256'], actual_full=radial.digest(H),
                     measured_retained=info['old_sha256'], actual_retained=held, reconstructed_retained=live,
                     retained_matrix_difference_relative=float(np.linalg.norm(kept_H-old._reference) /
                                                               max(1.,np.linalg.norm(kept_H))),
                     retained_indices_sha256=radial.digest(kept), added_indices_sha256=radial.digest(added),
                     coordinate_contract=reg, coordinate_file_sha256=radial.sha(data),
                     prior_coordinate_at_working_path=(radial.sha(a.out/coordinate_path)
                         if (a.out/coordinate_path).is_file() else None))
        radial.save(diagnostic,audit)
        require((info['reference_h_mm'],info['retained'],info['added']) == (.028,3745,780) and
                held == info['old_sha256'] and audit['actual_full'] == info['new_sha256'] == coords['natural_sha256']
                and np.array_equal(H,H.T), 'Changed stored natural matrix, retained block or symmetry')
        probes = frame.natural.reference_probes(model.size)
        apply = model.hessian_action(np.zeros(model.size))
        err = frame.natural.max_relative(H@probes,np.column_stack([apply(v) for v in probes.T]))
        audit['current_three_action_relative'] = float(err)
        radial.save(diagnostic,audit)
        require(err <= 2e-8, 'Original matrix fails the current physical HVPs')
        # Install the same measured owner in both coordinate systems before the full whitening and gauge checks.
        old._reference = kept_H
        model._reference = H
        install_file(coordinate,a.out/coordinate_path)
        install_file(data,(a.out/coordinate_path).with_suffix('.npz'))
        install_file(natural,a.out/native_path)
        for part in matrix['upper_parts']:
            relative = native_path.parent/part['file']
            install_file(source/relative,a.out/relative)
        return info

    # Keep the complete original reference away from working files made while rebuilding the smaller shell.
    adapt = frame.adapt
    def bind(fn,changes,**env):
        if fn is frame.natural.native_border:
            return original_border
        return adapt(fn,changes,**env)
    prepared = archive.previous.changed(original_work_and_frame,[
        ('storage.restore_native(z,a.out,dict(member=native','storage.restore_native(z,source,dict(member=native'),
        ('extract(z,a.out,index,specs','extract(z,source,index,specs'),
        ("extract(z,a.out,index.with_suffix('.npz')","extract(z,source,index.with_suffix('.npz')")],source=source)
    with patch.object(frame,'adapt',bind):
        return prepared(a,p,tmp)


def run(a, p, tmp):
    require(radial.sha(Path(previous.__file__)) == p['producer_sha256'],'Different previous saddle solver')
    original = previous.read(p['source_request'])
    stopped = previous.read(p['source_stop'])
    state = stopped['states']['saddle-M11-02/G3']
    require(stopped['archive'] == p['archive'] and stopped['archive']['original_request'] == p['source_request']
            and stopped['stops']['incomplete.json']['document']['reason'] == 'Different M11 coordinates in the restored reference'
            and len(stopped['states']) == 5 and all(r['source']['identical_original_index'] and
            r['state']['state_member_present'] for r in stopped['states'].values()) and
            (state['source']['completed'],state['source']['total'],state['state']['state']) ==
            (108,328,original['saved_G3_state']) and stopped['original_well'] == original['accepted_minimum'],
            'Different archived saddle state or preceding stop')
    def copy_sections(options, plan, proof, registration, dest):
        require(proof['contract'] == stopped['physical_contract'] and registration['archive_sha256'] ==
                stopped['history']['retained_source_sections.json']['document']['source'],
                'Different source ancestry for the retained sections')
        return previous.recover(options,plan,proof,stopped['archive'],dest)
    # The earlier issuer still supplies the 238 physical request and measured minimum.
    solver = branch.bound(previous.run,__file__=__file__,recover=copy_sections)
    with patch.object(archive,'work_and_frame',recover_frame):
        return solver(a,original,tmp)


if __name__ == '__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
