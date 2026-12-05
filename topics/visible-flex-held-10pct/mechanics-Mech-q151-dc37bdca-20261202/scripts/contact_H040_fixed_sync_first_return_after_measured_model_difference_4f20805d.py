"""Continue the measured H0.4 synchronous history after replaying its two original quadratures."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
import traceback
from zipfile import ZipFile


BASE = Path(__file__).resolve().parents[1]


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def store(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


def read_stopped_launch(a, plan, registration):
    evidence = plan['before']
    folder = a.grid_dir/'previous_launch'
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder/(str(evidence['artifact_id'])+'.zip')
    if not archive.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(evidence['artifact_id'])],check=True)
    require(archive.stat().st_size == evidence['zip_bytes'] and digest(archive) == evidence['zip_sha256'],
            'Different prior launch archive')
    with ZipFile(archive) as pack:
        pointer = pack.read('source_path_progress.json')
        require(sha256(pointer).hexdigest() == registration['pointer_sha256'], 'Changed restored prefix')
        failure = json.loads(pack.read('failure_select.json'))
        require(failure['error'] == evidence['failure'] and failure['type'] == 'ValueError',
                'A different chronological failure needs its own recovery')
        replay_bytes = pack.read('reference_replay.json')
        audit = a.out/'prior_launch'
        audit.mkdir(parents=True,exist_ok=True)
        (audit/'reference_replay.json').write_bytes(replay_bytes)
        (audit/'failure_select.json').write_bytes(pack.read('failure_select.json'))
        return json.loads(replay_bytes), json.loads(pointer)


def same_model_or_report(a, original_init):
    def init(history, out, model, request):
        stored = json.loads((out/'source_path_progress.json').read_bytes())
        prior = stored['physical_model']
        differences = {k:{'prior':prior.get(k),'current':model.get(k)}
                       for k in sorted(set(prior)|set(model)) if k not in prior or k not in model or prior[k] != model[k]}
        store(a.out/'current_history_identity.json', dict(differences=differences,
              prior_request=stored['request_sha256'],current_request=request))
        return original_init(history,out,model,request)
    return init


def run(a):
    require(digest(a.weight_plan) == a.weight_plan_sha256,'Changed continuation evidence')
    plan = json.loads(a.weight_plan.read_bytes())
    require(digest(a.resume) == a.resume_sha256 == plan['producer_resume_registration_sha256'],
            'Different measured prefix')
    reg = json.loads(a.resume.read_bytes())
    require(reg['owner_module']=='contact_two_synchronous_histories_from_natural_A_4f20805d' and
            reg['allowed_shell']==632 and reg['springs']==0 and reg['accepted_count']==4 and
            a.registration_sha256==reg['source_registration_sha256']==digest(a.registration),
            'Different H040 fixed synchronous history')
    import contact_two_synchronous_histories_from_natural_A_4f20805d as owner
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    import contact_639_first_return_primary_source_disk_4f20805d as continuation
    import contact_resume_4f20805d as frozen
    require(digest(owner.__file__)==plan['owner_sha256'] and digest(continuation.__file__)==plan['continuation_sha256'],
            'Different numerical owner')
    # The failed launch must contain the same restored path, earlier controls and measured source field.
    previous,pointer = read_stopped_launch(a,plan,reg)
    rr,z = branch_archive(reg,a.grid_dir/'restart')
    with z:
        key='reference_replay.json'
        reference_bytes=member(z,rr,key)
        require(sha256(reference_bytes).hexdigest()==plan['reference_replay_sha256'],'Changed prior reference')
        reference=json.loads(reference_bytes)
    keys=('material','anchor_index','reference_x','reference_d','operator','frame','fine_band_coordinates','natural_A_initial')
    require(all(previous[k]==reference[k] for k in keys) and pointer['physical_model']['fixture']==plan['fixture'] and
            pointer['physical_model']['centers']==plan['own_centers_sha256'] and pointer['physical_model']['bands']==reference['fine_weights'],
            'Different actual archived frame, coordinates or history')
    differences={rule:[i for i,(x,y) in enumerate(zip(previous[rule],reference[rule],strict=True)) if x!=y]
                 for rule in ('original_weights','fine_weights')}
    store(a.out/'prior_launch_quadrature_difference.json',dict(archive=plan['before'],different_indices=differences,
          reference_sha256=plan['reference_replay_sha256'],failed_replay_sha256=digest(a.out/'prior_launch'/'reference_replay.json'),
          prior_reference_g=reference['current']['projected_inf'],failed_reference_g=previous['current']['projected_inf']))
    bank_run, bank = branch_archive(plan['bank'],a.grid_dir/'registered_band_values')
    with bank, ExitStack() as stack:
        index_blob=member(bank,bank_run,'captured_pad_weights/index.json')
        require(sha256(index_blob).hexdigest()==plan['bank']['index_sha256'],'Changed material quadrature index')
        index=json.loads(index_blob)
        rows={(s['radial'],s['index']):s for s in index['rows']}
        require(index['complete'] and len(rows)==38 and index['source_geometry']==plan['source_geometry']==pointer['physical_model']['source_geometry'],
                'Different reference surface')
        source_weights={48:reference['original_weights'],96:reference['fine_weights']}
        for n, weights in source_weights.items():
            require(len(weights)==(13 if n==48 else 25) and
                    all(rows[n,i]['weight_sha256']==h for i,h in enumerate(weights)),
                    'The stored weights do not reproduce this particular history')
        original_freeze=frozen.freeze
        installed=False
        seen={}
        def freeze(root, manifest):
            nonlocal installed
            pair=original_freeze(root,manifest)
            if sys._getframe(2).f_code is not owner.execute.__code__:
                return pair
            require(not installed,'Material owner initialized twice')
            installed=True
            sys.path.insert(0,str(pair[0]))
            try:
                from contact_cycle_4f20805d import Contact
                from contact_source_path_history_4f20805d import History
                from contact_F15_30deg_fine_4f20805d import raw
                import numpy as np
            finally:
                del sys.path[0]
            initialize=Contact.__init__
            def construct(cp, shell, radial, angular, radius):
                initialize(cp,shell,radial,angular,radius)
                store(a.out/f'constructed_finger_rule_{radial}.json',dict(radial=radial,angular=angular,expected_centers=plan['own_centers_sha256'],current_centers=raw(cp.rest_centers),current_weights=[raw(b.weights) for b in cp.bands]))
                require((radial,angular) in ((48,1536),(96,3072)) and len(cp.bands)==len(source_weights[radial]) and
                        raw(cp.rest_centers)==plan['own_centers_sha256'],'Different physical finger fixture')
                changed=[]
                for i,b in enumerate(cp.bands):
                    row=rows[radial,i]
                    require(row['angular']==angular and row['shape']==list(b.weights.shape) and
                            (row['q_sha256'],row['u_sha256'],row['side_sha256'])==(raw(b.q),raw(b.u),raw(b.side)),
                            'Different material quadrature nodes')
                    expected=source_weights[radial][i]
                    if raw(b.weights)!=expected:
                        require(row['path']==f'captured_pad_weights/r{radial}_b{i:02d}.npz','Different material member')
                        payload=member(bank,bank_run,row['path'])
                        require(sha256(payload).hexdigest()==row['npz_sha256'],'Changed weight archive member')
                        with np.load(BytesIO(payload),allow_pickle=False) as values:
                            exact=values['weights'].copy()
                            require(all(np.array_equal(values[k],getattr(b,k)) for k in ('q','u','side')),
                                    'Reordered material nodes')
                        require(exact.shape==b.weights.shape and exact.dtype==b.weights.dtype and raw(exact)==expected and
                                np.array_equal(exact>0,b.weights>0) and np.linalg.norm(exact-b.weights)<2e-12*max(np.linalg.norm(exact),np.finfo(float).tiny),
                                'Different contact area or material measure')
                        changed.append(dict(index=i,locally_built=raw(b.weights),restored=expected))
                        b.weights=exact
                require([raw(b.weights) for b in cp.bands]==source_weights[radial],'Incomplete material quadrature replay')
                seen[str(radial)]=changed
                store(a.out/'registered_reference_weights.json',dict(target=plan['before']['case'],centers=raw(cp.rest_centers),changed=seen))
            stack.callback(setattr,Contact,'__init__',initialize)
            Contact.__init__=construct
            stack.callback(setattr,History,'__init__',History.__init__)
            History.__init__=same_model_or_report(a,History.__init__)
            return pair
        stack.callback(setattr,frozen,'freeze',original_freeze)
        frozen.freeze=freeze
        result=continuation.run(a)
        require(installed,'History did not build its registered source')
        return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('registration','cache','grid-dir','out','resume','weight-plan'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration-sha256','resume-sha256','weight-plan-sha256'):
        parser.add_argument('--'+key,required=True)
    parser.add_argument('--through-index',type=int,choices=range(145),default=144)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    args.stage='select'
    try:
        sys.exit(run(args))
    except Exception as exc:
        store(args.out/'failure_registered_source.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
