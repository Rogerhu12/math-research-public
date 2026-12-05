"""Follow each H150 fine phase history using its own completed coarse fields and natural references."""
import json
from pathlib import Path
from zipfile import ZipFile

import amplitude_H150_fine_history_from_own_coarse_fields_4f20805d as original

require, sha, save = original.require, original.sha, original.save
history, native, source = original.history, original.native, original.source
transport, harmonic = original.transport, original.harmonic


class OwnCoarseHistory(original.CoarseHistory):
    def __init__(self, a, z, spec, inventory, reference_inventory):
        import csv
        import io
        self.a, self.z, self.spec = a, z, spec
        self.h = inventory['h_mm']
        self.names = set(z.namelist())
        self.last = None
        require(len(self.names) == len(z.namelist()) and self.h in (.2,.4)
                and inventory['size'] == 'H150' and inventory['accepted_rows'] == 73
                and inventory['cycle_complete'] and inventory['fields_with_two_gradients'] == 72
                and inventory['new_source_integrals'] == inventory['new_equilibria'] == inventory['new_control_points'] == 0,
                'Different measured own-wall inventory')
        identity = json.loads(source.stored(z, 'history_identity.json',
                                    inventory['source_identity']['sha256'])[0])
        self.contract = identity['contract']
        require(self.contract == inventory['history_contract'] == spec['history_contract']
                and identity['h_mm'] == self.h and identity['expected_degrees'] == history.schedule(5.),
                'Different actual coarse controls or wall')
        self.material = json.loads(source.stored(z, 'source.json',
                                    inventory['source_material']['sha256'])[0])
        require(self.material['contract'] == self.contract and self.material['h_mm'] == self.h
                and self.material['size'] == 'H150' and self.material['n_coeff'] == 3009,
                'Different original material coordinates')
        table = source.stored(z, 'phase_history.csv', inventory['source_csv']['sha256'])[0]
        self.rows = list(csv.DictReader(io.StringIO(table.decode('utf8'), newline='')))
        require(len(self.rows) == 73 and [float(r['degree']) for r in self.rows] == history.schedule(5.)
                and all(int(r['index']) == i and r['leg'] == ('out' if i <= 36 else 'return')
                        and r['source_stationarity_both'] == 'True' for i,r in enumerate(self.rows)),
                'Different original complete chronology')
        require(float(self.rows[0]['total_J']) == 0. and float(self.rows[0]['C_over_C0']) == 1.,
                'The fine path must start at natural A')
        self.references = {}
        for path, rec in reference_inventory.items():
            doc = rec['document']
            body = source.stored(z, path, rec['sha256'])[0]
            require(json.loads(body) == doc and rec['verified_original_array']['sha256'] == doc['npz_sha256'],
                    'Different original reference registration')
            self.references[path] = dict(sha256=rec['sha256'], npz_sha256=doc['npz_sha256'],
                    H_sha256=doc.get('H_sha256',doc.get('identity',{}).get('H_sha256')))
        for tag, label in [('full','full_F5'),('retained','retained_canonical_F15')]:
            path = 'thickness_reference_cache/'+label+'/reference.json'
            ref = self.material['target_thickness_references'][tag]
            require(path in reference_inventory and reference_inventory[path]['document'] == ref
                    and ref['identity']['label'] == label and ref['identity']['h_mm'] == self.h
                    and ref['identity']['dimension'] == {'full':3009,'retained':2985}[tag]
                    and ref['assessment']['identified'], 'Different own target natural matrix')
        native_path = 'target_thickness_native/reference_cache/native_preconditioner/reference.json'
        require(native_path in reference_inventory
                and reference_inventory[native_path]['document']['contract'] == self.contract,
                'Different own coarse correction preconditioner')


def execute(a, registration, tmp):
    registered = original.registered
    parent = registered(a, registration['coarse_execution'])
    coarse_plan = registered(a, registration['coarse_physical'])
    inventory = registered(a, registration['own_inventory'])
    references = registered(a, registration['own_reference_inventory'])
    require(registration['h_mm'] in (.2,.4) and registration['size'] == 'H150'
            and registration['phase_step_degrees'] == 2.5 and registration['scheduled_controls'] == 145
            and coarse_plan['size'] == 'H150' and coarse_plan['h_mm'] == inventory['h_mm'] == registration['h_mm']
            and coarse_plan['degrees'] == history.schedule(5.) and coarse_plan['phase_step_degrees'] == 5
            and parent['underlying_history']['plan_sha256'] == registration['coarse_physical'][1]
            and parent['corrector_numeric_resume']['only_actual_same_state_resume']
            and inventory['local_originals']['execution']['sha256'] == registration['coarse_execution'][1]
            and inventory['local_originals']['physical']['sha256'] == registration['coarse_physical'][1],
            'Different own-wall coarse execution or requested fine controls')
    for name, expected in registration['operators'].items():
        require(sha(a.base/'scripts'/name) == expected, 'Changed numerical source '+name)
    for name, expected in parent['operators'].items():
        require(sha(a.base/'scripts'/name) == expected, 'Changed original history source '+name)
    frame = parent['archived_material_frame']
    native.install(a, [frame['parameter'],frame['parameter_sha256']], tmp, coarse_plan['first_point'])
    spec = dict(inventory['producer'], history_contract=inventory['history_contract'],
                history_identity_sha256=inventory['source_identity']['sha256'])
    require(spec['archive_sha256'] == registration['original_archive_sha256'], 'Different whole original archive')
    path = tmp/'actual_own_wall_coarse_history.zip'
    source.archive.archive_download(spec,path)
    fine = dict(coarse_plan,phase_step_degrees=2.5,degrees=history.schedule(2.5))
    with ZipFile(path) as z:
        coarse = OwnCoarseHistory(a,z,spec,inventory,references)
        coarse.install_references()
        physical_prepare = native.bind(native.prepare,history=native.proxy(native.history))
        old_prepare = history.prepared_model
        def prepare(args,plan,docs,temporary,target_h):
            result = physical_prepare(args,plan,docs,temporary,target_h)
            harmonic.observe(args,docs,result[0])
            return coarse.checked_model(result)
        history.prepared_model = prepare
        driver = dict(schema='q151-lossless-canonical-history-execution-v1',
            execution_entry_sha256=sha(Path(__file__)),execution_parameter_sha256=a.plan_sha,
            underlying_entry=dict(file=Path(history.__file__).name,sha256=sha(Path(history.__file__))),
            underlying_parameter=dict(file=registration['coarse_physical'][0],sha256=registration['coarse_physical'][1],
                                      fine_parameter=a.plan_sha,step_degrees=2.5),
            cache_operator_sha256=parent['fixed_sample_transport']['cache_operator_sha256'],
            original_physical_program_source_bytes_unmodified=True,physical_acceptance_gates_changed=False,
            coarse_source_archive=spec['archive_sha256'],actual_parent_per_control=True,
            own_coarse_inventory=registration['own_inventory'],
            own_reference_inventory=registration['own_reference_inventory'])
        if a.resume:
            _,mf = history.manifest_for(a,a.resume)
            require(mf['script_sha256'] == driver['execution_entry_sha256'] and a.plan_sha in mf['job']['args'],
                    'Different fine-history continuation')
        save(a.out/'cache_driver.json',driver)
        close = transport.mapped_transport()(history,a,parent,driver)
        try:
            opt, finish = transport.search.adapter(a)
            try:
                corrector,execution = opt.adapted_corrector(driver,parent['corrector_numeric_resume'])
                corrector.correct = transport.saved.retain_last_trial(corrector.correct)
                driver['numerical_corrector'] = execution
                save(a.out/'cache_driver.json',driver)
                original.actual_work(coarse,corrector)(a,fine,tmp)
            finally:
                finish()
        finally:
            close()
            history.prepared_model = old_prepare


if __name__ == '__main__':
    native.bind(history.main,work=execute)()
