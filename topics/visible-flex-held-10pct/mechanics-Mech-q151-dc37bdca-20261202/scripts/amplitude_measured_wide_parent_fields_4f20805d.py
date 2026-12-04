"""Authenticate the prior two natural components, the three actual parent fields and their traces."""
import json
from types import SimpleNamespace

import numpy as np

import amplitude_measured_meridian_pair_inputs_4f20805d as survey
import amplitude_measured_shoulder_second_space_4f20805d as refinement

wide, prior = survey.wide, survey.prior
orbits, paths, radial, nested = wide.orbits, wide.paths, wide.radial, wide.nested
signed, require = prior.signed, prior.require


def prepare(a, p, tmp):
    survey_plan = signed(a.base, *p['survey_plan'])
    result = signed(a.base, *p['survey_result'])
    source = survey_plan['source']
    folder, members = survey.manifest(a, source)

    def measured(path):
        return signed(folder, path, members[path]['sha256'])

    structure, metric, summary = (measured(n) for n in ('source.json', 'physical_metric.json', 'summary.json'))
    require(result['source_archive'] == source and result['new_equilibria'] == 0 and
            result['material_panels']['total_source_blocks'] == 1112 and set(result['cases']) == set(p['fields']) and
            summary['contract'] == structure['contract'] and summary['all_requested_returned'], 'Changed paired source survey')
    old_plan = signed(a.base, *survey_plan['broad_scientific_plan'])
    earlier_plan = signed(a.base, *old_plan['distribution_plan'])
    registered = signed(a.base, *earlier_plan['angular_request'])
    earlier, earlier_members = prior.authenticate(a, registered['producer'], registered['manifest_sha256'])
    l3_source = signed(earlier, 'source.json', earlier_members['source.json']['sha256'])
    l3_metric = signed(earlier, 'physical_metric.json', earlier_members['physical_metric.json']['sha256'])
    l3, rules, _ = orbits.geometry(a, registered, l3_source, l3_metric)
    old, identity = wide.bands.build(l3, old_plan['target_positive_band_knots'], old_plan['maximum_knot_offset'])
    require(identity['physical_parent_index_sha256'] == structure['space']['physical_parent_index_sha256'] and
            [b['actual_q'] for b in identity['bands']] == [b['actual_q'] for b in structure['space']['bands']] and
            old.size == 3711 and l3.size == 3447 and [r.meta for r in rules] == structure['radial_rules'] and
            old.grid.q[old.rings].tolist() == structure['material_rings'], 'Different 3711-column parent basis or axes')
    new, basis = refinement.build(old, p['target_positive_band_knots'], p['maximum_knot_offset'])
    prefix = 'reference_matrices/' + metric['reference'] + '/'
    files = {n for n in members if n.startswith(prefix)}
    require(files and metric['extended']['old_dimension'] == l3.size and metric['extended']['new_columns'] == 264
            and metric['extended']['source_rule'] == rules[0].meta, 'Missing measured natural matrix')
    items = {}
    for key, target in p['fields'].items():
        loc = result['cases'][key]
        meta = summary['final'][key]
        doc = measured(meta['result'])
        state = measured('points/' + key + '/progress.json')
        f, witness = state['field'], state['sample_witness']
        require(target['h_mm'] == loc['h_mm'] == doc['h_mm'] and loc['control'] == doc['control'] and
                meta['source_stationarity'] and all(doc['complete_and_retained_stationarity'].values()) and
                meta['sha256'] == target['point_sha256'] == members[meta['result']]['sha256'] and
                f == meta['field'] == doc['actual_field'] and state['contract'] == doc['contract'] and state['G3_valid'] and
                f['x_sha256'] == target['x_sha256'] == loc['states'][1] == witness['x_sha256'] and
                f['npz_sha256'] == members[f['member']]['sha256'] and f['x_sha256'] == members[f['member']]['npy_raw_payload_sha256']['x.npy'] and
                witness['sha256'] == members[witness['file']]['sha256'], 'Different measured parent or original control: ' + key)
        prior_obs = doc['source_G5_256']
        signature = loc['signed_readback']['wide_shoulders']['combined']['signed']
        peaks = [prior_obs['quadrature_mid_abs'], prior_obs['maximum_surface_abs'],
                 prior_obs['quadrature_exterior_abs'], prior_obs['quadrature_interior_abs']]
        require(signature == [prior_obs['membrane_J'], prior_obs['bending_J'], *peaks] and
                loc['spaces'] == ['L3', 'wide_shoulders'], 'Published same-field observations changed')
        files.update((f['member'], witness['file']))
        items[key] = dict(h=doc['h_mm'], row=doc['control'], document=doc, point=meta['sha256'], state=state)
    archive, proof = wide.original.spectra.fetch_members(a, source['producer'], sorted(files), tmp)
    require(all(proof['members'][k] == members[k]['sha256'] for k in files), 'Different signed numerical payload')
    components, audit = paths.sweeps.take_metric(archive, metric['reference'], old.size)
    require(audit == metric['extended'] and set(components) == {'membrane', 'bending'} and
            all(radial.digest(c) == p['parent_component_sha256'][k] == audit['component_sha256'][k]
                for k,c in components.items()), 'Changed natural membrane or bending component')
    current_parent_identity = nested.signature(dict(contract=structure['contract'], source_rule=rules[0].meta,
        geometry=paths.sweeps.bank.layout(old), old=audit['exact_old_matrix_sha256']))
    for item in items.values():
        state = item['state']
        f = state['field']
        x = nested.checked_x(archive / f['member'], f['x_sha256'], state['contract'])
        paths.corrector.verify_witness(SimpleNamespace(out=archive), state, old, item['row'], x)
        item['x'], item['transfer'] = wide.original.local.mer.embed(new, x, item['row']['degree'])
    return new, rules, basis, items, components, structure, current_parent_identity == metric['reference']
