"""Follow the D150 phase path in its own scaled geometry from the measured 5-degree archive."""
import inspect
import json
import shutil

import numpy as np
from pathlib import Path
from zipfile import ZipFile

import amplitude_H150_fine_history_from_own_coarse_fields_4f20805d as original

import amplitude_canonical_D150_F5_history_4f20805d as history
import amplitude_D150_complete_material_control_replay_4f20805d as material_rows

require, sha, save = original.require, original.sha, original.save
native, source = original.native, original.source
transport, harmonic = original.transport, original.harmonic


class OwnCoarseHistory(original.CoarseHistory):
    def __init__(self, a, z, spec, inventory, reference_inventory, actual_fields, scale):
        import csv
        import io
        self.a, self.z, self.spec = a, z, spec
        self.h, self.scale = inventory['h_mm'], scale
        self.field_owners = actual_fields
        self.original_references = reference_inventory
        self.names = set(z.namelist())
        self.last = None
        require(len(self.names) == len(z.namelist()) and self.h == .6 and scale != 1.
                and inventory['size'] == 'D150' and inventory['accepted_rows'] == 73
                and inventory['cycle_complete'] and inventory['fields_with_two_gradients'] == 72
                and inventory['new_source_integrals'] == inventory['new_equilibria'] == inventory['new_control_points'] == 0,
                'Different measured own-wall inventory')
        identity = json.loads(source.stored(z, 'history_identity.json',
                                    inventory['source_identity']['sha256'])[0])
        self.contract = identity['contract']
        require(self.contract == inventory['history_contract'] == spec['history_contract']
                and identity['size'] == 'D150' and identity['scale'] == scale
                and identity['h_mm'] == self.h and identity['expected_degrees'] == history.schedule(5.),
                'Different actual coarse controls or wall')
        self.material = json.loads(source.stored(z, 'source.json',
                                    inventory['source_material']['sha256'])[0])
        require(self.material['contract'] == self.contract and self.material['h_mm'] == self.h
                and self.material['size'] == 'D150' and self.material['n_coeff'] == 3009
                and self.material['scale'] == scale and self.material['own_D150_natural_A_ancestry'],
                'Different original material coordinates')
        table = source.stored(z, 'phase_history.csv', inventory['source_csv']['sha256'])[0]
        self.rows = list(csv.DictReader(io.StringIO(table.decode('utf8'), newline='')))
        require(len(self.rows) == 73 and [float(r['degree']) for r in self.rows] == history.schedule(5.)
                and all(int(r['index']) == i and r['leg'] == ('out' if i <= 36 else 'return')
                        and r['source_stationarity_both'] == 'True' for i,r in enumerate(self.rows)),
                'Different original complete chronology')
        require(float(self.rows[0]['total_J']) == 0. and float(self.rows[0]['C_over_C0']) == 1.,
                'The fine path must start at natural A')
        require(len(actual_fields) == len(self.rows) and actual_fields[0]['natural_initial_state']
                and all(t['index'] == i and t['degree'] == float(r['degree']) and t['leg'] == r['leg']
                        and t['document_sha256'] == r['document_sha256']
                        and t['field_and_two_gradients_available'] == (i > 0)
                        for i,(t,r) in enumerate(zip(actual_fields,self.rows,strict=True))),
                'Different original 72 D150 coefficient and gradient owners')
        self.references = {}
        for path, rec in reference_inventory.items():
            doc = rec['document']
            body = source.stored(z, path, rec['sha256'])[0]
            require(json.loads(body) == doc and rec['verified_original_array']['sha256'] == doc['npz_sha256'],
                    'Different original reference registration')
            self.references[path] = dict(sha256=rec['sha256'], npz_sha256=doc['npz_sha256'],
                    H_sha256=doc.get('H_sha256',doc.get('identity',{}).get('H_sha256')))
        for tag, label in [('full','full_F5_D150'),('retained','retained_canonical_F15_D150')]:
            path = 'thickness_reference_cache/'+label+'/reference.json'
            ref = self.material['target_thickness_references'][tag]
            require(path in reference_inventory and reference_inventory[path]['document'] == ref
                    and ref['identity']['label'] == label and ref['identity']['h_mm'] == self.h
                    and ref['identity']['dimension'] == {'full':3009,'retained':2985}[tag]
                    and ref['assessment']['identified'], 'Different own target natural matrix')
        native_path = 'D150_native/reference_cache/native_preconditioner/reference.json'
        require(native_path in reference_inventory
                and reference_inventory[native_path]['document']['contract'] == self.material['target_reference_contract']
                and len(reference_inventory) == 4 and 'reference_cache/native_preconditioner/reference.json' in reference_inventory,
                'Different own coarse correction preconditioner')

    def install_references(self):
        for name, record in self.original_references.items():
            # The H150 natural tensor at the source of the homothety is delivered
            # by the original D150 incoming() with its own signed manifest.
            if name == 'reference_cache/native_preconditioner/reference.json':
                continue
            array = record['verified_original_array']
            for member, checksum in ((name, record['sha256']), (array['member'],array['sha256'])):
                target = self.a.out / member
                target.parent.mkdir(parents=True, exist_ok=True)
                if not target.exists():
                    with self.z.open(member) as incoming, target.open('wb') as output:
                        shutil.copyfileobj(incoming,output)
                require(sha(target) == checksum, 'Different original D150 natural reference '+member)
        audit = self.material['D150_homothety']
        member = 'D150_homothety.json'
        require(audit['document'] == member, 'Different D150 geometry audit')
        body = source.stored(self.z,member,audit['sha256'])[0]
        dest = self.a.out / member
        if dest.exists():
            require(dest.read_bytes() == body,'Different resumed D150 geometry audit')
        else:
            dest.write_bytes(body)

    def native_zero(self,a,model,contract):
        require(model.size == 3009 and model.h == self.h and model.scale == self.scale
                and contract == model.target_reference_contract == self.material['target_reference_contract']
                and a.out == self.a.out / 'D150_native','Different D150 native corrector owner')
        prefix = 'D150_native/reference_cache/native_preconditioner/'
        doc = self.original_references[prefix+'reference.json']['document']
        require(doc['contract'] == contract,'Different D150 correction metric')
        with np.load(self.a.out/(prefix+'natural_native.npz'),allow_pickle=False) as data:
            H = np.array(data['H'],copy=True)
        require(H.shape == (3009,3009) and np.isfinite(H).all()
                and original.digest(H) == doc['H_sha256'],'Different D150 native tangent')
        return H

    def load(self,model,i):
        result = super().load(model,i)
        if result is not None:
            owner = self.field_owners[i]
            _,_,point = result
            require(point['original_node'] == owner['node_contract'] and point['x_sha256'] == owner['x_sha256']
                    and all(point[k+'_sha256'] == owner[k+'_payload_sha256'] for k in original.LABELS),
                    'Different own D150 coarse candidate')
        return result

    unchanged_parent = native.bind(original.CoarseHistory.unchanged_parent,history=history)

    def checked_model(self,result):
        model = result[0]
        require(model.scale == self.scale and model.h == self.h
                and abs(model.natural_C-float(self.rows[0]['C_mm'])) <= 1.e-9
                and model.target_reference_contract == self.material['target_reference_contract']
                and model.D150_phase_coordinate_map == self.material['D150_phase_coordinate_map']
                and model.D150_homothety['sha256'] == self.material['D150_homothety']['sha256'],
                'Different D150 homothety, rings or native allowance')
        identity = json.loads((self.a.out/'history_identity.json').read_bytes())
        require(identity['scale'] == self.scale and identity['size'] == 'D150',
                'Different fine-history specimen')
        return native.bind(original.CoarseHistory.checked_model,history=history)(self,result)


def d150_candidate():
    text = inspect.getsource(original.interpolate_or_read)
    for old,new in [("schema='q151-canonical-F5-thickness-actual-phase-history-v1'",
                     "schema='q151-D150-canonical-F5-actual-phase-history-v1'"),
                    ("size='H150',scale=1.","size='D150',scale=model.scale")]:
        require(text.count(old) == 1,'Changed coarse candidate recording layout')
        text = text.replace(old,new)
    env = dict(original.interpolate_or_read.__globals__,history=history)
    exec(compile(text,original.__file__+'::D150_candidate','exec'),env)
    return env['interpolate_or_read']


def execute(a, registration, tmp):
    registered = original.registered
    parent = registered(a, registration['coarse_execution'])
    coarse_plan = registered(a, registration['coarse_physical'])
    inventory = registered(a, registration['own_inventory'])
    references = registered(a, registration['own_reference_inventory'])
    actual_fields = registered(a,registration['accepted_coarse_fields'])
    require(registration['h_mm'] == .6 and registration['size'] == 'D150'
            and registration['phase_step_degrees'] == 2.5 and registration['scheduled_controls'] == 145
            and coarse_plan['size'] == 'D150' and registration['scale'] == coarse_plan['scale'] and coarse_plan['h_mm'] == inventory['h_mm'] == registration['h_mm']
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
        coarse = OwnCoarseHistory(a,z,spec,inventory,references,actual_fields,coarse_plan['scale'])
        coarse.install_references()
        physical_prepare = native.bind(native.prepare,history=native.proxy(native.history))
        event = registered(a,parent['zero_face_event']['execution_parameter'])
        a.D150_control_replay = event['complete_control_replay']
        old_prepare,old_inherited = history.prepared_model,history.inherited
        def prepare_H(args,plan,docs,temporary,target_h):
            result = physical_prepare(args,plan,docs,temporary,target_h)
            harmonic.observe(args,docs,result[0])
            return result
        history.inherited = native.proxy(old_inherited,prepared_model=prepare_H)
        def prepare_D(*args):
            result = material_rows.prepare(*args,module=history,implementation=old_prepare)
            return coarse.checked_model(result)
        history.prepared_model = prepare_D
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
                work = native.bind(original.actual_work,history=history,interpolate_or_read=d150_candidate())
                work(coarse,corrector)(a,fine,tmp)
            finally:
                finish()
        finally:
            close()
            history.prepared_model,history.inherited = old_prepare,old_inherited


if __name__ == '__main__':
    native.bind(history.main,work=execute)()
