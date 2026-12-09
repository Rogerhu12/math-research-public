"""Deliver a completed ordered M28 natural matrix to the registered F51 frame."""
from hashlib import sha256
from pathlib import Path
import json
from types import FunctionType
from zipfile import ZipFile

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io
import establish_H060_full_F51_physical_coordinates_and_natural_metric_4f20805d as frame
import accumulate_H060_M28_original_natural_tangent_in_ordered_stages_4f20805d as stage


HERE = Path(__file__).resolve()
FRAME = ['scripts/establish_H060_full_F51_physical_coordinates_and_natural_metric_4f20805d.py',
         'c1f3d7ae3d4c5040c301a9bf14b694fd42cff373b286dcb7d58bf9c3a3c20fc8']
STAGE = ['scripts/accumulate_H060_M28_original_natural_tangent_in_ordered_stages_4f20805d.py',
         '7f6d2707d907b2c31b93a7066d0d0515a2cdb53038f4b0d39fd904cd4c4bf0d2']
READ = ['scripts/read_H060_M28_original_ordered_natural_tangent_checkpoint_4f20805d.py',
        '121f07767cffbe69f8dce09aef7ccbff76d4efe3e9b1de221e6bf1b4fe24a713']
COPY = 'ordered_M28_final_source_index.json'
DELIVERY = 'ordered_M28_final_delivery.json'
TARGET = 'target_M28_H0'


def originals(p, paths, a, original, registration, driver):
    for spec, module in ((FRAME, frame), (STAGE, stage)):
        io.require(io.signed(spec).resolve() == Path(module.__file__).resolve(),
                   'Different registered frame or ordered natural stage')
    source = io.doc(stage.MOBILE_PLAN)
    changed = {'frame_worker', 'implementations', 'continued', 'completed_natural_stage'}
    io.require({k:v for k,v in p.items() if k not in changed} ==
               {k:v for k,v in source.items() if k not in changed} and
               p['frame_worker'] == [HERE.relative_to(io.BASE).as_posix(), io.digest(HERE)] and
               p['implementations'] == source['implementations'] + [STAGE, READ, p['frame_worker']],
               'Different 545 field, frozen model, material sources or F51 implementation')
    return frame.originals(p, paths, a, original, registration, driver)


def verified(p):
    registered = p['completed_natural_stage']
    io.require(isinstance(registered, dict) and set(registered) == {'archive', 'readback'},
               'Missing completed M28 stage registration')
    actual = io.doc(registered['readback'])
    arc = registered['archive']
    io.require(actual['schema'] == stage.READ_SCHEMA and actual['reader'] == READ and
               actual['verified_archive_read'] is True and actual['complete'] is True and
               actual['done'] == actual['total'] == 84 and actual['archive'] == arc and
               actual['expected_execution'] == [arc['run_id'],arc['job_id'],arc['source_commit']] and
               actual['untouched_545_completed_material_tiles'] == 4436 and
               actual['current_field_material_integrations'] == actual['new_equilibria'] == 0,
               'Different completed natural stage or audited physical archive')
    owner = actual['owner']
    io.require(owner['physical_registration'] == stage.MOBILE_PLAN and owner['embedded_receipt'] == p['current'] and
               owner['field_archive'] == p['archives']['field'] and owner['tangent_sha256'] == stage.TANGENT and
               owner['free_shell_sha256'] == stage.FREE and owner['size'] == 4121 and
               (owner['thickness_mm'],owner['K'],owner['M'],owner['meridians'],owner['meridians_per_batch']) ==
               (.6,24,28,168,2) and owner['total'] == 84,
               'Different original M28 chart, stencil or completed 545 source')
    return actual


def unpack_index(data, actual):
    ref = actual['index']
    io.require(ref == [stage.INDEX, len(data), sha256(data).hexdigest()] and 0 < len(data) < 100000,
               'Different complete final stage index bytes')
    idx = json.loads(data)
    io.require(idx['complete'] is True and idx['done'] == idx['total'] == 84 and
               idx['producer'] == actual['producer'] and idx['owner'] == actual['owner'] and
               idx['original_H0_comparison'] == actual['original_H0_comparison'],
               'Different actual ordered matrix index')
    final = idx['final_matrix']
    io.require(final['kind'] == 'final' and final['done'] == 84 and final['shape'] == list(stage.SHAPE) and
               final['dtype'] == '<f8' and final['raw'] == actual['final_raw'] and len(final['parts']) == 33,
               'Different completed, symmetrized natural matrix')
    return final


def saved_parts(folder, final, archive=None):
    parts = []
    for j, row in enumerate(final['parts']):
        source, size, digest = row['member']
        first = j * stage.ROWS
        count = min(stage.ROWS, stage.SHAPE[0] - first)
        io.require(source == 'natural_M28/final_084/%03d.npz' % j and 0 < size < 5000000 and
                   row['first'] == first and row['count'] == count, 'Different ordered row layout')
        leaf = TARGET + '_%03d.npz' % j
        path = folder/leaf
        if not path.is_file():
            if archive is None:
                return None
            io.write(path, io.signed_member(archive, row['member']))
        io.require(path.stat().st_size == size and io.digest(path) == digest,
                   'Different inherited final row ' + leaf)
        parts.append([leaf,first,size,digest,row['raw'],[count,stage.SHAPE[1]]])
    return parts


def receive(folder, owner, p, a):
    actual = verified(p)
    folder.mkdir(parents=True, exist_ok=True)
    index = folder/COPY
    final = None
    parts = None
    if index.is_file():
        final = unpack_index(index.read_bytes(), actual)
        parts = saved_parts(folder, final)
    cached = parts is not None
    if not cached:
        arc = actual['archive']
        transport = io.module(p['transport'])
        path, _, _ = transport.backup_file(io.spec(arc), a.grid_dir/'downloads')
        with ZipFile(path) as pack:
            checked, ref = stage.archive_checkpoint(pack, arc, actual['physical_plan'], actual['physical_job'])
            data = pack.read(stage.INDEX)
            io.require(ref == actual['index'] and checked['producer'] == actual['producer'],
                       'Different physical checkpoint or producing job')
            final = unpack_index(data, actual)
            parts = saved_parts(folder, final, pack)
            io.write(index, data)
    native = dict(owner=owner,raw=final['raw'],shape=final['shape'],parts=parts)
    native_index = folder/(TARGET+'.json')
    if native_index.is_file():
        io.require(json.loads(native_index.read_bytes()) == native, 'Different native coordinate row index')
    else:
        io.save(native_index, native)
    delivery = dict(registration=p['completed_natural_stage'],index=actual['index'],
                    producer=actual['producer'],final_raw=final['raw'],
                    final_matrix_parts=33,natural_batches_completed=84,new_natural_batches=0,
                    original_raw_matched=actual['original_H0_comparison']['matched'])
    receipt = folder/DELIVERY
    if receipt.exists():
        io.require(json.loads(receipt.read_bytes()) == delivery, 'Different inherited natural-matrix delivery')
    else:
        io.save(receipt, delivery)
    def already_received():
        raise RuntimeError('Missing native coordinate index after completed natural matrix delivery')
    return frame.rows(folder, TARGET, owner, already_received)


def physical_frame(a, p, paths, registration, reg, base, retained, foot, v24, guard):
    def rows(folder, name, owner, calculate):
        if name != TARGET:
            return frame.rows(folder, name, owner, calculate)
        return receive(folder, owner, p, a)
    source = frame.physical_frame
    io.require(source.__closure__ is None, 'Different original physical frame scope')
    measured = FunctionType(source.__code__, dict(source.__globals__,rows=rows),
                            source.__name__,source.__defaults__)
    measured.__kwdefaults__ = source.__kwdefaults__
    return measured(a, p, paths, registration, reg, base, retained, foot, v24, guard)
