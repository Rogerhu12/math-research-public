"""Locate the remaining exterior strain peak on the two accepted H150/.8 full-amplitude fields."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_four_outstanding_face_peak_locations_4f20805d as profiles
import amplitude_two_shoulder_states_from_archived_native_grid_4f20805d as recovery

source = profiles.sources
bind, proxy = recovery.binding.bind, recovery.binding.proxy


def measure(a, spec, tmp):
    envelope = profiles.signed(a.base, *spec['grid_envelope'])
    profiles.require(envelope['physical_plan'] == spec['physical_plan'], 'Different registered meridian model')
    recovery.install_grid(a, envelope, tmp)
    name = 'H150_h080-a90-i00'
    profiles.require(spec['selected'] == {name: ['exterior']}, 'Unexpected face or physical state')
    models = {}
    evidence = {}

    def geometry(args, cfg, current, preceding, directory):
        old, rules = source.wide_model(args, cfg, preceding)
        inserted = profiles.signed(args.base, *cfg['inserted_science_plan'])
        middle, basis = source.inner.survey.inserted.build(
            old, inserted['target_positive_band_knots'], inserted['maximum_knot_offset'])
        original, = source.docs(args, cfg['metric_owner'], ['source.json'], directory)
        source.check_basis(middle, basis, original, rules)
        full, info = source.refinement.appended(middle, cfg)
        source.check_basis(full, info, current, rules)
        subset, ids, _, sub_info = recovery.measured.shoulder_subset(full, cfg, {})
        registration, = source.docs(args, spec['producer'], ['shoulder_only_reference.json'], directory)
        profiles.require([old.size, middle.size, subset.size, full.size] == [3711, 3975, 4107, 4173]
                and subset.size == registration['coordinates'] and name in registration['field_labels']
                and registration['physical_indices_sha256'] == profiles.radial.digest(ids)
                and sub_info['physical_parent_index_sha256'] == registration['basis']['physical_parent_index_sha256']
                and [b['actual_q'] for b in sub_info['bands']] == [b['actual_q'] for b in registration['basis']['bands']],
                'Changed shoulder-only physical basis, supports or component ordering')
        models.update(old=old, middle=middle, subset=subset, full=full, ids=ids)
        return old, full, rules[1]

    def original_embedding(full, x, angle):
        profiles.require(full is models['full'] and len(x) == models['old'].size, 'Wrong preceding physical field')
        y, first = source.refinement.mer.embed(models['middle'], x, angle)
        z, second = source.refinement.mer.embed(full, y, angle)
        evidence['parent_chain'] = [first, second]
        return z, second

    def restored_fields(args, owner, labels, model, directory):
        root, members = source.inputs.manifest(args, owner)

        def read(folder, member, sha):
            if folder != root or (folder / member).is_file():
                return profiles.signed(folder, member, sha)
            profiles.require(member == 'points/' + name + '/result.json' and members[member]['sha256'] == sha,
                             'Unregistered physical result')
            field, = source.docs(args, owner, [member], directory)
            return field

        return bind(profiles.fields, signed=read)(args, owner, labels, model, directory)

    def actual_fields(args, owner, labels, model, directory):
        if model is models['old']:
            return restored_fields(args, owner, labels, model, directory)
        profiles.require(model is models['full'] and owner == spec['producer'], 'Unexpected corrected-field producer')
        records = restored_fields(args, owner, labels, models['subset'], directory)
        doc, sha, x, witness = records[name]
        profiles.require(len(x) == doc['actual_coordinate_count'] == 4107 and doc['retained_coordinate_count'] == 3711,
                         'Wrong solved shoulder field dimension')
        # The sampler and native jets stay bound to the actual 4173 model. Its 66 omitted
        # coordinates are exactly zero in the physical 4107 subspace for this measurement.
        view = SimpleNamespace(parent=models['subset'], parent_indices=models['ids'], size=model.size,
                jets=model.jets, sample=model.sample, local_edges=model.local_edges,
                projected_equator=model.projected_equator, gauge=model.gauge)
        y, transfer = source.refinement.mer.embed(view, x, doc['control']['degree'])
        profiles.require(np.array_equal(y[models['ids']], x) and np.count_nonzero(y) == np.count_nonzero(x),
                         'Lift changed the corrected physical coefficients')
        evidence['corrected_embedding'] = transfer
        return {name: (doc, sha, y, witness)}

    physics = proxy(source, refinement=proxy(source.refinement, mer=proxy(source.refinement.mer, embed=original_embedding)))
    run = bind(profiles.measured_profiles, model_pair=geometry, fields=actual_fields, sources=physics)
    result = run(a, spec, tmp)
    profiles.require('corrected_embedding' in evidence and 'parent_chain' in evidence,
                     'Missing original-to-common-coordinate transfer')
    profiles.radial.save(a.out / spec['size'] / 'coordinate_replay.json', evidence)
    return result


if __name__ == '__main__':
    bind(profiles.main, measured_profiles=measure, __file__=__file__)()
