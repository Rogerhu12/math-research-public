"""Follow the registered H150 wall at 2.5-degree intervals from its own natural and coarse fields."""
import csv
import inspect
import io
import json
import shutil
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_canonical_F5_recovered_history_4f20805d as history
import amplitude_archived_canonical_material_frame_4f20805d as native
import amplitude_archived_native_harmonic_replay_4f20805d as harmonic
import amplitude_actual_history_mapped_return_search_4f20805d as transport
import amplitude_H060_fine_return135_actual_same_control_corrector_4f20805d as physical
import read_H080_measured_return135_through_last_original_control_4f20805d as source

require = history.require
save = history.radial.save
sha = history.radial.sha
digest = history.radial.digest
LABELS = ('G3', 'G5')


def registered(a, identity):
    path, checksum = identity
    return json.loads(source.archive.original(a.base / path, checksum))


def get_array(z, name, fingerprint, key):
    data, _ = source.stored(z, name, fingerprint)
    with np.load(io.BytesIO(data), allow_pickle=False) as record:
        return np.array(record[key], copy=True)


class CoarseHistory:
    def __init__(self, a, z, spec, received, thickness, references):
        self.h, self.references = thickness, references
        self.a, self.z, self.spec = a, z, spec
        self.last = None
        self.names = set(z.namelist())
        require(len(self.names) == len(z.namelist()) and received['accepted_rows'] == 73
                and received['cycle_complete'] and received['producer'] == spec['archive_sha256'],
                'Different full wall-specific reference archive')
        identity = json.loads(source.stored(z, 'history_identity.json', spec['history_identity_sha256'])[0])
        require(identity['contract'] == spec['history_contract'] and identity['h_mm'] == self.h
                and identity['expected_degrees'] == history.schedule(5.), 'Different 5-degree control history')
        self.contract = identity['contract']
        self.material = json.loads(source.stored(z, 'source.json')[0])
        require(self.material['contract'] == self.contract and self.material['h_mm'] == self.h
                and self.material['size'] == 'H150' and self.material['n_coeff'] == 3009,
                'Different material on the candidate fields')
        table = source.stored(z, 'phase_history.csv', received['source_csv']['sha256'])[0]
        self.rows = list(csv.DictReader(io.StringIO(table.decode('utf8'), newline='')))
        require(len(self.rows) == 73 and [float(r['degree']) for r in self.rows] == history.schedule(5.)
                and all(int(r['index']) == i and r['leg'] == ('out' if i <= 36 else 'return')
                        and r['source_stationarity_both'] == 'True' for i,r in enumerate(self.rows)),
                'Different actual coarse fields or chronology')

    def install_references(self):
        for label, ref in self.material['target_thickness_references'].items():
            name = ref['identity']['label']
            require(name == {'full':'full_F5', 'retained':'retained_canonical_F15'}[label]
                    and ref['identity']['h_mm'] == self.h and ref['assessment']['identified'],
                    'Different target-thickness reference')
            folder = 'thickness_reference_cache/' + name + '/'
            registered_ref = self.references[folder+'reference.json']
            require(ref['npz_sha256'] == registered_ref['npz_sha256'] and
                    ref['identity']['H_sha256'] == registered_ref['H_sha256'],
                    'Different coarse target natural matrix or whitening map')
            for member in ('reference.json','whitening.npz'):
                path = self.a.out / (folder + member)
                path.parent.mkdir(parents=True, exist_ok=True)
                if member == 'reference.json':
                    content = source.stored(self.z, folder + member)[0]
                    require(source.archive.digest(content) == registered_ref['sha256'] and json.loads(content) == ref, 'Different wall-specific whitening receipt')
                    if path.exists():
                        require(path.read_bytes() == content, 'Different resumed wall-specific reference')
                    else:
                        path.write_bytes(content)
                elif path.exists():
                    require(sha(path) == ref['npz_sha256'], 'Different restored whitening array')
                else:
                    with self.z.open(folder + member) as original, path.open('wb') as dest:
                        shutil.copyfileobj(original, dest)
                    require(sha(path) == ref['npz_sha256'], 'Changed original wall-specific whitening array')

    def native_zero(self, a, model, contract):
        require(model.h == self.h and model.size == 3009 and contract == self.fine_contract,
                'Different owner for the correction preconditioner')
        prefix = 'target_thickness_native/reference_cache/native_preconditioner/'
        doc = self.references[prefix+'reference.json']
        record = json.loads(source.stored(self.z, prefix+'reference.json',doc['sha256'])[0])
        require(record['H_sha256'] == doc['H_sha256'] and record['npz_sha256'] == doc['npz_sha256'],
                'Different numerical preconditioner at this wall')
        require(record['contract'] == self.contract, 'Different coarse native tangent owner')
        H = get_array(self.z, prefix+'natural_native.npz', record['npz_sha256'], 'H')
        require(H.shape == (3009,3009) and np.isfinite(H).all() and digest(H) == record['H_sha256'],
                'Different actual native correction tangent')
        save(self.a.out/'original_wall_native_preconditioner.json',
             dict(source_archive=self.spec['archive_sha256'], source_contract=self.contract,
                  actual_array_sha256=record['H_sha256'], fine_history=contract))
        return H

    def load(self, model, i):
        if self.last is not None and self.last[0] == i:
            return self.last[1]
        row = self.rows[i]
        key = row['document']
        if not key or key not in self.names:
            return None
        data, ident = source.stored(self.z, key, row['document_sha256'])
        point = json.loads(data)
        require(point['contract'] == self.contract and point['index'] == i and point['h_mm'] == model.h == self.h
                and point['degree'] == float(row['degree']) and point['source_stationarity_both']
                and point['same_fixed_material_dictionary_for_every_control'], 'Different candidate point')
        field = point['field']
        refs = [point.get(label+'_force') for label in LABELS]
        if field['member'] not in self.names or any(r is None or r['member'] not in self.names for r in refs):
            return None
        checked = source.numerical(self.z, point, point['node_contract'])
        require(set(checked['forces']) == set(LABELS), 'Missing archived gradient')
        x = get_array(self.z, field['member'], field['npz_sha256'], 'x')
        grad = {label:get_array(self.z, ref['member'], ref['npz_sha256'], 'g')
                for label,ref in zip(LABELS,refs,strict=True)}
        result = x, physical.as_raw(point,x,grad), dict(coarse_index=i, degree=point['degree'], original=ident,
                original_node=point['node_contract'], x_sha256=field['x_sha256'],
                G3_sha256=refs[0]['g_payload_sha256'], G5_sha256=refs[1]['g_payload_sha256'])
        self.last = i, result
        return result

    def unchanged_parent(self, model, solver, lower, row, index, parent_x, start):
        degree=row['degree']
        if index%2 == 0:
            i=index//2
        elif 45. <= degree <= 135.:
            i=9 if index < 72 else 45
        else:
            return None
        data=self.load(model,i)
        if data is None:
            return None
        x,raw,owner=data
        if not (np.array_equal(x,start) or np.array_equal(x,parent_x)):
            return None
        if index%2:
            off,cs=model.projected_equator(np.deg2rad(degree))
            if np.max(np.abs(off+cs@x))>=1.e-8:
                return None
        _,okay=physical.assess(history,model,solver,lower,degree,x,raw)
        return (x,raw['G3']) if okay else None

    def edge_length(self, i, x):
        if i==1:
            return float(np.linalg.norm(x))
        prior=self.rows[i-1]
        if prior['document'] not in self.names:
            return None
        doc=json.loads(source.stored(self.z,prior['document'],prior['document_sha256'])[0])
        field=doc['field']
        if field['member'] not in self.names:
            return None
        previous=get_array(self.z,field['member'],field['npz_sha256'],'x')
        require(doc['contract']==self.contract and doc['index']==i-1 and digest(previous)==field['x_sha256'],
                'Different previous field on the coarse branch')
        return float(np.linalg.norm(x-previous))

    def checked_model(self, result):
        model, solver, lower, rules, chart = result[:5]
        require(model.h == self.h and model.size == 3009 and self.material['physical_rules'] == [r.meta for r in rules]
                and self.material['fixed_dictionary_chart'] == chart
                and self.material['target_thickness_references'] == model.target_thickness_references,
                'Fine and coarse histories use different quadrature, coordinates, or natural matrices')
        identity = json.loads((self.a.out/'history_identity.json').read_bytes())
        require(identity['expected_degrees'] == history.schedule(2.5) and identity['h_mm'] == self.h
                and identity['contract'] != self.contract, 'Missing independent fine control sequence')
        self.fine_contract = identity['contract']
        return result


def descent(start, trial, delta):
    old = 1000.*start['observables']['total_J']
    new = 1000.*trial['observables']['total_J']
    slope = float(start['gradient'] @ delta)
    return dict(E_start_Nmm=old, E_trial_Nmm=new, slope_Nmm=slope,
                accepted=bool(np.isfinite(slope) and slope < 0 and new < old and new <= old+1.e-4*slope))


def interpolate_or_read(coarse, a, model, solver, lower, rules, node, index, parent,
                        parent_x, start, pre, valid, row, rec, folder):
    # This function is entered only before the first numerical iterate at the
    # current fine control. Existing point and source checkpoints stay with their parent.
    angle = row['degree']
    is_plateau = 45. <= angle <= 135.
    if index % 2 == 0:
        candidate_index = index//2
    elif is_plateau:
        candidate_index = 9 if index < 72 else 45
    else:
        candidate_index = (index+1)//2
    data = coarse.load(model,candidate_index)
    if data is None:
        return start, pre, valid, None
    candidate, raw, owner = data
    method = dict(source_archive=coarse.spec['archive_sha256'], candidate=owner, actual_parent=parent,
                  fine_node=node, original_projected_start_sha256=digest(start), fine_degree=angle)
    exact_control = index%2 == 0 or is_plateau
    identical= np.array_equal(start,candidate) or np.array_equal(parent_x,candidate)
    if valid and not (exact_control and identical):
        return start,pre,valid,None
    if not exact_control:
        # Midpoint between our current parent and the next coarse field on this
        # leg. It remains only an initial trial until a physical G3 descent step.
        proposal = history.corrector.seed(model, solver, row, parent_x + .5*(candidate-parent_x))
        if np.array_equal(proposal,start):
            return start,pre,valid,None
        trial = history.fields.physical(a, a.out/'source_fields'/'G3', model, rules[0],
                 coarse.fine_contract, dict(point=dict(x=proposal,h=coarse.h)))['point']
        method.update(type='coarse_edge_interpolation',G3=descent(pre,trial,proposal-start))
        save(folder/'coarse_candidate.json',method)
        if method['G3']['accepted']:
            item=dict(row=row)
            reading,okay=history.shared.row_status(model,lower,solver,item,proposal,trial)
            rec.update(projected_predictor_G3=reading,projected_predictor_G3_valid=okay,
                       fine_trial_start_sha256=digest(proposal),coarse_candidate=method)
            return proposal,trial,okay,None
        return start,pre,valid,None
    off, cs = model.projected_equator(np.deg2rad(angle))
    C,S = off + cs@candidate
    if index%2 and max(abs(C),abs(S)) >= 1.e-8:
        return start,pre,valid,None
    readings,okay = physical.assess(history,model,solver,lower,angle,candidate,raw)
    if not okay:
        return start,pre,valid,None
    same_parent = np.array_equal(parent_x,candidate)
    same_start = np.array_equal(start,candidate)
    method.update(type='same_physical_parent_at_new_control' if same_parent else 'coarse_field_at_fine_control',
                  identical_to_fine_parent=same_parent,identical_to_projected_start=same_start)
    if not same_parent and not same_start:
        delta=candidate-start
        measured_length = coarse.edge_length(candidate_index,candidate)
        method.update(original_coarse_edge_norm=measured_length,
                      fine_step_norm=float(np.linalg.norm(candidate-parent_x)))
        if measured_length is None or method['fine_step_norm'] > measured_length+64*np.finfo(float).eps*max(1.,np.linalg.norm(candidate)):
            save(folder/'coarse_candidate.json',method)
            return start,pre,valid,None
        method['G3']=descent(pre,raw['G3'],delta)
        if not method['G3']['accepted']:
            save(folder/'coarse_candidate.json',method)
            return start,pre,valid,None
        fine_start=history.fields.physical(a,a.out/'source_fields'/'G5',model,rules[1],
                   coarse.fine_contract,dict(point=dict(x=start,h=coarse.h)))['point']
        method['G5']=descent(fine_start,raw['G5'],delta)
        if not method['G5']['accepted']:
            save(folder/'coarse_candidate.json',method)
            return start,pre,valid,None
    save(folder/'coarse_candidate.json',method)
    # Rebind actual field, gradients and witness to the fine parent's contract.
    rec.update(G3=readings['G3'],G3_valid=True,G3_numeric_layout=a.current_G3_layout,coarse_candidate=method)
    history.corrector.field(a,folder,rec,candidate,0,'G3_assessed',model,row)
    forces={label:history.first.force_record(a,folder,label,candidate,raw[label]['gradient'],node) for label in LABELS}
    point=dict(schema='q151-canonical-F5-thickness-actual-phase-history-v1',contract=coarse.fine_contract,
        node_contract=node,index=index,degree=angle,size='H150',scale=1.,h_mm=coarse.h,n_coeff=model.size,
        C0_mm=model.natural_C,material_ring_q=model.grid.q[model.rings].tolist(),control=row,
        actual_previous_parent=parent,field=rec['field'],G3=readings['G3'],G5=readings['G5'],
        G3_force=forces['G3'],G5_force=forces['G5'],G3_status='G3_assessed',source_stationarity_both=True,
        source_quadrature=history.paths.separate(readings['G3'],readings['G5'],row),
        same_fixed_material_dictionary_for_every_control=True,uncomputed_tail_reused=False,
        complete_deformed_stability_classification=False,coarse_candidate=method)
    return candidate,raw['G3'],True,point


def actual_work(coarse, corrector):
    text=inspect.getsource(history.work)
    anchor="        settled = progress.exists() and json.loads(progress.read_bytes())['status'] in ("
    require(text.count(anchor)==1,'The actual point progress entry changed')
    insertion="""        if not progress.exists():
            start, pre, valid, reused = interpolate_or_read(coarse,a,model,solver,lower_solver,rules,
                node,index,parent,parent_x,start,pre,valid,row,rec,folder)
            if reused is not None:
                radial.save(destination,reused)
                rows.append(table_row(index,degree,nout,reused,str(destination.relative_to(a.out)),radial.sha(destination)))
                parent_x = start
                save_summary(a,contract,rows,degrees)
                continue
"""
    original_read="""            pre = fields.physical(a, a.out / 'source_fields' / 'G3', model, rules[0], contract,
                                  dict(point=item))['point']"""
    require(text.count(original_read)==1,'Changed original projected-parent source read')
    preferred="""            available = coarse.unchanged_parent(model,solver,lower_solver,row,index,parent_x,start)
            if available is None:
                pre = fields.physical(a, a.out/'source_fields'/'G3',model,rules[0],contract,dict(point=item))['point']
            else:
                rec['unadjusted_projected_start_sha256'] = rec['initial_projected_start_sha256']
                start,pre=available
                item['x']=start
                rec['initial_projected_start_sha256']=radial.digest(start)"""
    text=text.replace(original_read,preferred)
    scope=dict(history.work.__globals__,coarse=coarse,interpolate_or_read=interpolate_or_read,
               corrector=corrector,first=native.proxy(history.first,native_preconditioner=coarse.native_zero))
    exec(compile(text.replace(anchor,insertion+anchor),history.__file__+'::actual_fine_coarse_candidates','exec'),scope)
    return scope['work']


def execute(a, registration, tmp):
    parent=registered(a,registration['coarse_execution'])
    coarse_plan=registered(a,registration['coarse_physical'])
    coarse_source=registered(a,registration['archive_registration'])
    received=registered(a,registration['actual_complete_history'])
    require(parent['underlying_history']['plan_sha256']==registration['coarse_physical'][1]
            and coarse_plan['size']=='H150' and coarse_plan['h_mm']==registration['h_mm']
            and coarse_plan['degrees']==history.schedule(5.) and coarse_plan['phase_step_degrees']==5
            and parent['corrector_numeric_resume']['only_actual_same_state_resume'],
            'Different wall-specific physical source or previous corrector')
    full = registered(a,registration['source_join'])
    require(full['wall_mm'] == registration['h_mm'] and full['accepted_nodes'] == 73
            and full['original_archive']['sha256'] == coarse_source['archive_sha256']
            and full['history_contract'] == coarse_source['history_contract']
            and registration['size'] == coarse_plan['size'] == 'H150'
            and registration['phase_step_degrees'] == 2.5 and registration['scheduled_controls'] == 145,
            'Different measured wall, initial history, or requested fine controls')
    for name,signed in registration['operators'].items():
        require(sha(a.base/'scripts'/name)==signed,'Changed numerical source '+name)
    for name,signed in parent['operators'].items():
        require(sha(a.base/'scripts'/name)==signed,'Changed coarse history operator '+name)
    fine=dict(coarse_plan,phase_step_degrees=2.5,degrees=history.schedule(2.5))
    frame=parent['archived_material_frame']
    native.install(a,[frame['parameter'],frame['parameter_sha256']],tmp,coarse_plan['first_point'])
    zip_path=tmp/'actual_same_wall_5deg.zip'
    source.archive.archive_download(coarse_source,zip_path)
    with ZipFile(zip_path) as original:
        coarse=CoarseHistory(a,original,coarse_source,received,registration['h_mm'],registration['target_reference_documents'])
        coarse.install_references()
        physical_prepare=native.bind(native.prepare,history=native.proxy(native.history))
        old=history.prepared_model
        def prepare(args,plan,docs,temporary,target_h):
            result=physical_prepare(args,plan,docs,temporary,target_h)
            harmonic.observe(args,docs,result[0])
            return coarse.checked_model(result)
        history.prepared_model=prepare
        driver=dict(schema='q151-lossless-canonical-history-execution-v1',execution_entry_sha256=sha(Path(__file__)),
            execution_parameter_sha256=a.plan_sha,underlying_entry= dict(file=Path(history.__file__).name,sha256=sha(Path(history.__file__))),
            underlying_parameter=dict(file=registration['coarse_physical'][0],sha256=registration['coarse_physical'][1],
                                      fine_parameter=a.plan_sha,step_degrees=2.5),
            cache_operator_sha256=parent['fixed_sample_transport']['cache_operator_sha256'],
            original_physical_program_source_bytes_unmodified=True,physical_acceptance_gates_changed=False,
            coarse_source_archive=coarse_source['archive_sha256'],actual_parent_per_control=True)
        if a.resume:
            path,mf=history.manifest_for(a,a.resume)
            require(mf['script_sha256']==driver['execution_entry_sha256'] and a.plan_sha in mf['job']['args'],
                    'Different fine-history continuation')
        save(a.out/'cache_driver.json',driver)
        close=transport.mapped_transport()(history,a,parent,driver)
        try:
            opt,finish=transport.search.adapter(a)
            try:
                corrector,execution=opt.adapted_corrector(driver,parent['corrector_numeric_resume'])
                corrector.correct=transport.saved.retain_last_trial(corrector.correct)
                driver['numerical_corrector']=execution
                save(a.out/'cache_driver.json',driver)
                actual_work(coarse,corrector)(a,fine,tmp)
            finally:
                finish()
        finally:
            close()
            history.prepared_model=old


if __name__=='__main__':
    native.bind(history.main,work=execute)()
