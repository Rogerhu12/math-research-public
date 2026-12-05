"""Continue one connected M11 branch from the measured negative middle at h=.00218 mm."""
from pathlib import Path
from zipfile import ZipFile
import json
import shutil
import tempfile

import numpy as np

import fold_a90_actual_pair_M9_M11_shared_material_4f20805d as previous
import receive_a90_M11_original_material_work_and_connected_sections_4f20805d as receiver
from fold_source_blocks_4f20805d import spans

branch, radial, require = previous.branch, previous.radial, previous.require
inputs, center, space = previous.inputs, previous.center, previous.space


def restore_original(a, plan, proof, role, temp):
    archive = temp/'original-M11.zip'
    receiver.archive_source.archive_download(plan, archive)
    restored = {}
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Repeated original archive member')

        def put(name, sha):
            path = Path(name)
            require(not path.is_absolute() and '..' not in path.parts, 'Unregistered relative archive name')
            if name in restored:
                require(restored[name] == sha, 'Conflicting registered member')
                return a.out/path
            target = a.out/path
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(name) as src, target.open('wb') as dest:
                shutil.copyfileobj(src, dest, 4*1024*1024)
            require(radial.sha(target) == sha, 'Different source member '+name)
            restored[name] = sha
            return target

        for reference in proof['reference_matrices']:
            head = put(reference['member'], reference['sha256'])
            entries = json.loads(head.read_bytes())['matrices'][reference['label']]['upper_parts']
            for part in entries:
                filename = str(Path(reference['member']).parent / part['file'])
                put(filename, part['sha256'])
        coordinates = proof['coordinate_arrays']
        for key in ('index','data'):
            put(coordinates[key]['member'], coordinates[key]['sha256'])
        groups = {'M9_embeddings', 'same_middle_M11'}
        if role == 'minimum':
            groups.update(('minimum-M11-01','minimum-M11-02'))
        for cursor in proof['section_cursors']:
            name = cursor['member']
            if Path(name).parts[1] not in groups:
                continue
            doc = json.loads(put(name, cursor['sha256']).read_bytes())
            require(doc['contract_sha256'] == cursor['contract_sha256'] and
                    doc['completed'] == cursor['completed'] and doc['total'] == cursor['total'],
                    'Different source accumulator')
            for entries in doc['members'].values():
                for part in entries:
                    require(part['file'] == part['sha256']+'.npz', 'Different hashed source slice')
                    put(str(Path(name).parent / part['file']), part['sha256'])
        for state in proof['latest_states']:
            if Path(state['member']).parts[1] in groups:
                put(state['member'], state['sha256'])
                put(state['state'], state['checkpoint_sha256'])
    archive.unlink()
    radial.save(a.out/'original_M11_blocks_recovery.json', dict(role=role,
        artifact_id=plan['archive_id'],archive_sha256=plan['archive_sha256'],
        members=len(restored),restored_record_sha256=branch.nested.signature(restored)))


def exact_contract(source, rule, h, xsha, direction_hashes, phase):
    return branch.nested.signature(dict(source=source,material=rule.meta,h_mm=h,
        x_sha256=xsha,directions=direction_hashes,phase=phase,blocks=len(spans(rule))))


def run(a,p,tmp):
    for key, expected in p['operators'].items():
        require(radial.sha(a.base/key)==expected, 'Changed continuation operator '+key)
    read = lambda spec: center.physical.verified(a,spec)
    registration = read(p['archive_registration'])
    old = read(registration['producer_request'])
    proof = read(p['observed_original'])
    role = p['role']
    require(role in ('minimum','saddle') and all(radial.sha(a.base/k)==s for k,s in old['operators'].items())
            and registration['producer_entry'][1]==radial.sha(Path(previous.__file__)),
            'Different original M11 operator')
    identity = branch.nested.signature([registration['producer_request'][1], registration['producer_entry'][1],
                                        old['pair'], old['middle_G5_checkpoint']])
    require(proof['physical_contract']==identity and proof['original_M9_pair']==old['pair']
            and proof['archive_sha256']==registration['archive_sha256']
            and proof['shared_middle']['G5_state']==p['shared_middle']
            and proof['branches']['minimum']['steps'][0]['G5_state']==p['initial_high']
            and proof['stopping_record']['status']=='time_budget', 'Different measured branch origin')
    if a.resume:
        run_id, attempt, case, _, _ = a.resume.split('/')
        mf = json.loads((a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(mf['script_sha256']==radial.sha(Path(__file__)) and
                a.request_sha in mf['job']['args'], 'Different continuation role or source')
        branch.bound(branch.restore,__file__=__file__)(a,identity,tmp)
    else:
        restore_original(a,registration,proof,role,tmp)
    radial.save(a.out/'identity.json',dict(contract=identity,request_sha256=a.request_sha,
              original_request_sha256=registration['producer_request'][1],role=role,original_entry=registration['producer_entry']))
    pair=read(old['pair'])
    with tempfile.TemporaryDirectory(dir=tmp) as folder:
        oldsetup,_=center.frame(a,old,Path(folder))
    reference_id=branch.nested.signature(dict(run=identity,role='native_M11_plus24',h_mm=oldsetup[0].h,
        original=radial.digest(oldsetup[0]._reference),keep=proof['native_source']['retained_indices_sha256'],
        add=radial.digest(np.arange(19*65*3,23*65*3))))
    require((a.out/'reference_matrices'/reference_id/'index.json').is_file(),
            'The M11 natural matrix is absent from this restored frame')
    setup,kept,added,frame=space.build(a,identity,oldsetup)
    model,_,_,L,D,_,rules=setup
    require(frame['fixed_basis_sha256']==proof['native_source']['fixed_basis_sha256']
            and frame['lift_sha256']==proof['native_source']['lift_sha256']
            and radial.digest(model._reference)==proof['coordinate_arrays']['natural_sha256'],
            'Changed measured M11 source frame')
    a.target_h_mm=proof['h_mm']
    previous.fold.wall(model,a.target_h_mm)
    parents=inputs.parent_states(a,old,pair,tmp,oldsetup,setup)
    del oldsetup
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    a.solve_section=inputs.make_solver(parents)
    source=dict(study=identity,angle_deg=90,K=65,M=11,target_h_mm=a.target_h_mm,source_rules=a.source_kernels,
        original_24_phase_units=radial.digest(model.phase_units),old_indices_sha256=radial.digest(kept),
        new_indices_sha256=radial.digest(added),control_space=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    report=dict(contract=identity,role=role,h_mm=a.target_h_mm,original_archive=registration['archive_sha256'],
        original_pair=old['pair'],from_same_M11_middle=p['shared_middle'],status='restored_original',
        critical_thickness=None,branch=dict(steps=[],accepted_root=None))
    def save():
        radial.save(a.out/'M11_connected_'+role+'.json',report)
    save()
    with center.at_wall(a,model,a.target_h_mm,identity):
        # Check both original accumulators before reading their completed gradients.
        # No previously accepted material block is evaluated on this path.
        for order in (3,5):
            tag='G'+str(order)
            phase='embedded_incremental_material_work'
            idx=a.out/'points/M9_embeddings'/tag/'states/blocks'/phase/'index.json'
            entry=json.loads(idx.read_bytes())
            positions=[radial.digest(parents[name,order][0]['x']) for name in ('saddle','middle','minimum')]
            signature=exact_contract(source,rules[order],a.target_h_mm,positions[0],
                                     positions[1:]+[radial.digest(L),radial.digest(D)],phase)
            require(entry['contract_sha256']==signature and entry['completed']==entry['total']==len(spans(rules[order]))
                    and radial.sha(idx)==proof['embedded_M9_work'][tag]['source']['index_sha256'],
                    'Previously completed material-source work is not in this physical frame')
        initial_work=inputs.first_work(a,setup,kept,parents,source,lambda:None)
        for tag, group in initial_work.items():
            require(group['source']['resumed_blocks']==group['source']['completed_blocks'] and
                    all(row['gradient_sha256']==proof['embedded_M9_work'][tag]['fields'][key]['gradient_sha256']
                        for key,row in group['fields'].items()), 'Different original complete first variation')
        report['reused_complete_material_work']={tag:group['source'] for tag,group in initial_work.items()}
        initial=parents['middle',5][0]
        mid,record=previous.section(a,setup,source,identity,'same_middle_M11',initial,initial['m']['C_mm'])
        require(mid is not None and mid['sha']==p['shared_middle'] and mid['summary']['measured_reaction_sign']==-1,
                'Different actual negative M11 branch parent')
        report['shared_middle']=record
        if role=='minimum':
            prefix=a.out/'points/minimum-M11-02/G5'
            pointer=json.loads((prefix/'progress.json').read_bytes())
            if pointer['checkpoint_sha256']==p['partial_G5_state']:
                idx=prefix/'states/blocks/full_section/index.json'
                part=json.loads(idx.read_bytes())
                signature=exact_contract(source,rules[5],a.target_h_mm,pointer['x_sha256'],
                                         [radial.digest(D),radial.digest(L[:,0])],'full_section')
                require(part['contract_sha256']==signature and 236<=part['completed']<=part['total']==556,
                        'Original incomplete G5 source cannot resume in this physical frame')
                report['initial_G5_cursor']=dict(completed=part['completed'],total=part['total'],source=signature,
                                                 state=pointer['checkpoint_sha256'])
            else:
                require(a.resume is not None, 'Original partial G5 state changed')
        save()
        point,status=previous.trace(a,setup,source,identity,role,mid,parents,pair,report['branch'],save)
        report['status']=status
        if point is not None:
            require(report['branch']['accepted_root']['from_same_M11_middle']==p['shared_middle'],
                    'Qualified root missing its measured common parent')
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
