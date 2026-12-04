"""Resume a saved source iteration at its measured field, energy and Cartesian gradient."""
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np

import amplitude_actual_iteration_cached_history_4f20805d as history_driver
import amplitude_actual_canonical_F5_first_point_4f20805d as first

numerical = history_driver.numerical
require = history_driver.cached.require
sha = history_driver.cached.sha
ordinary_restore = history_driver.compatible_restore
ordinary_energy_gradient = numerical.ResumeCache.energy_gradient


def register_force(a, history_contract, spec):
    """Read the signed point before the history replaces its unresolved result."""
    folder = a.out / first.safe_member(spec['folder'])
    point_path = folder / 'point_result.json'
    progress_path = folder / 'progress.json'
    require(sha(point_path) == spec['point_sha256'] and sha(progress_path) == spec['progress_sha256'],
            'The restored source field differs from its signed point or progress')
    point = json.loads(point_path.read_bytes())
    progress = json.loads(progress_path.read_bytes())
    field = point['field']
    require(point['contract'] == history_contract and point['node_contract'] == progress['contract']
            and point['actual_previous_parent'] == progress['actual_previous_parent']
            and point['index'] == spec['index'] and point['degree'] == spec['degree']
            and point['size'] == spec['body'] and point['h_mm'] == spec['thickness_mm']
            and point['control']['target_mm'] is None and point['source_stationarity_both'] is False
            and point['G3_status'] == progress['status'] == 'G3_iteration_budget'
            and field == progress['field'] and field['iteration'] == spec['iteration']
            and field['x_sha256'] == spec['x_sha256'], 'Changed parent or numerical budget state')
    state_file = a.out / first.safe_member(field['member'])
    require(sha(state_file) == field['npz_sha256'], 'Changed state archive')
    with np.load(state_file, allow_pickle=False) as state:
        x = state['x'].copy()
    require(first.radial.digest(x) == field['x_sha256'], 'Changed source coordinates')
    g = first.saved_force(a, folder, 'G3', x, progress['contract'])
    require(g is not None and first.radial.digest(g) == spec['gradient_sha256'] ==
            point['G3_force']['g_payload_sha256'], 'Changed original Cartesian G3 force')
    last = progress['history'][-1]
    energy = float(last['U_J'])
    require(last['iteration'] == field['iteration'] and np.isfinite(energy)
            and abs(energy - point['G3']['total_J']) <= 1e-13, 'Changed source energy')
    a.archived_budget_force = dict(folder=folder, node=progress['contract'], x=field['x_sha256'],
        source=progress['G3_numeric_layout'], E=1000. * energy, g=g,
        parent=progress['actual_previous_parent'], iteration=field['iteration'],
        original=progress['original'], projected_inf=point['G3']['projected_inf'])


def compatible_restore(history, installed, driver):
    # The generic driver also accepts a later budget produced by this execution entry.
    driver['accepted_previous_cache_entries'].append(driver['execution_entry_sha256'])
    restore = ordinary_restore(history, installed, driver)
    spec = driver['requested_corrector_numeric_resume']['archived_budget_force']

    def checked(a, contract, temporary, identity):
        restore(a, contract, temporary, identity)
        if a.resume != spec['producer']:
            return
        _, manifest = history.manifest_for(a, a.resume)
        receipt = json.loads((a.out / 'restoration.json').read_bytes())
        require(receipt['manifest_sha256'] == spec['manifest_sha256'] and
                manifest['source_sha'] == spec['source_commit'], 'Different measured source producer')
        register_force(a, contract, spec)
    return checked


def recovered_energy_gradient(cache, q, x):
    saved = getattr(cache.a, 'archived_budget_force', None)
    if saved is not None and cache.g is None and cache.folder == saved['folder'] and (
            cache.owner['node_contract'] == saved['node'] and
            cache.owner['physical_state_sha256'] == saved['x'] == first.radial.digest(x) and
            cache.owner['original'] == saved['original'] and
            cache.owner['actual_previous_parent'] == saved['parent']):
        if cache.owner['source_layout'] == saved['source']:
            cache.E, cache.g = saved['E'], saved['g']
            cache.events['source_of_gradient'] = 'signed G3_force at the previous physical iteration'
            cache.events['original_iteration'] = saved['iteration']
            cache.events['original_energy_J_converted_to_N_mm'] = True
            cache.events['previous_BFGS_inverse_available'] = False
        else:
            cache.events['archived_force_miss'] = 'source layout changed; evaluate original G3'
            cache._record()
    return ordinary_energy_gradient(cache, q, x)


if __name__ == '__main__':
    with patch.object(history_driver, '__file__', __file__), \
         patch.object(history_driver, 'compatible_restore', compatible_restore), \
         patch.object(numerical.ResumeCache, 'energy_gradient', recovered_energy_gradient):
        history_driver.main()
