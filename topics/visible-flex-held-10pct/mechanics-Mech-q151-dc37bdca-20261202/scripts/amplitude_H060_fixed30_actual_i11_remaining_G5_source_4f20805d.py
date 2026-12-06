"""Complete the G5 read of the saved G3-stationary H.6 upper valley control."""
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import amplitude_H060_fixed30_peak_and_two_valley_controls_from_23_measured_gradients_4f20805d as previous

original, radial, require = previous.original, previous.radial, previous.require
HERE = Path(__file__).resolve()


def recover(a, p, tmp, source, formal):
    m = previous.registered_document(a, p['manifest'])
    arc = p['archive']
    require(formal['archive'] == arc and m['source_sha'] == arc['source_commit'] and
            str(m['run_id']) == str(arc['run_id']) and m['case'] == arc['archive_name'].split('-1-', 1)[1] and
            m['script_sha256'] == p['previous_entry_sha256'] and p['request'][1] in m['job']['args'] and
            m['solver_step'] == 'success', 'Different original three-control continuation')
    pack = tmp / 'measured_H060_fixed30_three_controls.zip'
    previous.parent.archive_download(arc, pack)
    try:
        with ZipFile(pack) as z:
            require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate archived field')
            for name, row in m['outputs'].items():
                if name.startswith(('fields/i00/', 'fields/i13/')) or name in (
                    'H060_30_full_fixed_curve_adjacent_material.json', 'mapped_samples.json',
                    'source_short_krylov.json','source_trial_energy_read.json'):
                    continue
                previous.copy_member(z, name, a.out, row)
    finally:
        pack.unlink(missing_ok=True)
    identity = json.loads((a.out/'curve_identity.json').read_bytes())
    require(identity['contract'] == source['source_contract'] and
            (identity['inputs']['h_mm'],identity['inputs']['degree'],identity['inputs']['physical'],
             identity['inputs']['fixed_directions']) == (.6,30,3009,3001),
            'Different H.6 fixed section')
    return identity['contract']


def stationary_point(corrected, deadline, formal):
    record = formal['pending_i11']

    def measured(a, folder, rec, seed, row, solver, oldsolver, rule, H, pre):
        saved = json.loads((folder/'progress.json').read_bytes())
        field = saved['field']
        require(saved['contract'] == rec['contract'] == record['contract'] and
                saved['original'] == rec['original'] == record['parent'] and
                field == record['field'] and saved['G3'] == record['G3'] and
                saved['G3_valid'] and saved['G3']['stationarity_pass'] and saved['status'] == 'G3_assessed',
                'Different measured G3 equilibrium at the upper valley control')
        path = a.out/field['member']
        require(radial.sha(path) == field['npz_sha256'], 'Different saved coefficients')
        with np.load(path, allow_pickle=False) as z:
            x = z['x'].copy()
            require(str(z['contract']) == rec['contract'] and int(z['iteration']) == field['iteration'] and
                    x.shape == seed.shape == (3009,) and radial.digest(x) == field['x_sha256'],
                    'Different saved physical state')
        witness = saved['sample_witness']
        require(witness['x_sha256'] == field['x_sha256'] and
                radial.sha(a.out/witness['file']) == witness['sha256'], 'Different deformation witness')
        with np.load(a.out/witness['file'], allow_pickle=False) as z:
            actual = original.joint.sampled_jets(solver.s,x)
            require(max(original.source.measure.max_relative(v,w) for v,w in zip(actual,z['jets'],strict=True)) < 1.e-8,
                    'Different six jets on the saved field')
        return x,saved

    return original.real_fixed_point(SimpleNamespace(correct=measured))


def run(a,p,tmp):
    require(radial.sha(Path(previous.__file__)) == p['previous_entry_sha256'], 'Different source operator')
    previous_request = json.loads(previous.parent.bound(a,p['request']).read_bytes())
    formal = previous.registered_document(a,p['formal'])
    require(formal['selected'] == [11,13,0] and formal['accepted'] == [0,13] and
            formal['pending_i11']['G5']['remaining_blocks'] == 20, 'Different source boundary')
    previous_request['selected_controls'] = [11]
    legacy = previous.registered_document(a,p['legacy_point'])
    require(legacy['field'] == formal['pending_i11']['parent']['field'] and legacy['h_mm'] == .6 and
            legacy['degree'] == 30 and legacy['L2_source_qualified'], 'Different 2985 parent')
    original_rule = original.joint.CheckedRule

    class RemainingRule(original_rule):
        def fields(self,x):
            order = self.rule.meta['order']
            require(order in (3,5) and radial.digest(x) == formal['pending_i11']['field']['x_sha256'],
                    'Different measured source or coefficient field')
            token = original.nested.signature(dict(physical=self.contract,field=radial.digest(x),rule=self.rule.meta))
            path = self.folder/token/'physical.npz'
            require(path.is_file(), 'Missing original source accumulator')
            with np.load(path,allow_pickle=False) as z:
                count = int(z['done'])
                require(str(z['signature']) == token and
                        (count == 328 if order == 3 else 536 <= count <= 556), 'Changed registered source prefix')
            if order == 5 and count == 536:
                partial = formal['pending_i11']['G5']
                require(str(path.relative_to(self.args.out)) == partial['file'] and
                        radial.sha(path) == partial['archive_member_sha256'], 'Different original G5 accumulator')
            return super().fields(x)

    def window(a0,base,tmp0,source):
        return recover(a0,p,tmp0,source,formal)

    with patch.object(previous,'recover',window), patch.object(previous,'WINDOWS',(11,)), \
         patch.object(previous,'budgeted_point',lambda c,d:stationary_point(c,d,formal)), \
         patch.object(previous,'__file__',str(HERE)), patch.object(original.joint,'CheckedRule',RemainingRule):
        return previous.run(a,previous_request,tmp)


if __name__ == '__main__':
    previous.previous.bind(original.joint.main,run=run)()
