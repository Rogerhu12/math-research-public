"""Continue a measured 639-coordinate chronological path with its own predecessor states."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import resource
import shutil
import sys
import traceback

BASE=Path(__file__).resolve().parents[1]
OWNERS={"contact_H040_lower_free_histories_from_A_4f20805d":"5e703e8e81496ca17306d9c1bb409679ae17641daed97858134a239f20773b79","contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d":"68208bff3ba58044f5004e650f32a1f1e4b2e452ee27b4fbf372c696236ad05f","contact_H020_free_H080_fixed_sync_natural_histories_4f20805d":"6ca823e471c267e9523e1a18176336f11be3d2b35370378d2bb65a00ab1066e3","contact_H040_soft_free_A_original_penalty_repr_4f20805d":"7cd5a5ea424dc8e33726203d4540c95322528983faa431643f9b766e19e40fb0"}
HELPERS={"contact_639_chronological_chord_and_halfturn_4f20805d.py":"0103ea71ddfa5fe64203ed480f4fa98e0b86305c3b91620d1f9e5749bbad4ada","contact_held_639_recent_material_search_4f20805d.py":"1f61f4c689676a5f630a6c1df490ff1a6b46ce6fea7ef5b2bbb9c42b9c802ad0","contact_held_private_tile_capacity_4f20805d.py":"ae7610560dcdc9e1aba8b59de3af49cc29e8fac39392e8c8ae8fc39a2215ab58","contact_held_source_event_continuation_4f20805d.py":"f27992ce87a62ccca5d6ce10d877414f0ec427cd8ce5279f183954881a0a3b2a"}

HELPERS.update({"contact_held_rule_priority_disk_budget_4f20805d.py":"8e540f1821d9eb7249c547b070430aef8582a29ff2546fdca9e92d5ce6d7c5c1","contact_held_private_tile_descriptor_quota_4f20805d.py":"b7bea5e647c0dbbf5bf6788aa72c6da99447afaf0e2eb2c8dfde122e3ccb43e3"})

HELPERS['contact_639_independent_source_geometry_4f20805d.py']='a51353b6981f6cf8057e80c1fd93bc6e5787a977f2c7c0f1c22146af43cacd31'

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def check(condition, reason):
    if not condition:
        raise ValueError(reason)

def save(path, value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')

def restore_path(a, reg):
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    run,archive=branch_archive(reg,a.grid_dir/'restart')
    with archive as z:
        pointer=json.loads(member(z,run,'source_path_progress.json'))
        check(run['script_sha256']==reg['original_script_sha256'] and
              run['script_sha256'] in (OWNERS[reg['owner_module']],
                    '7881650bed53802c0aca58c098e68f2f4117f62f3729ba59bb124ec33d401f99',digest(__file__)) and
              run['job']['args'][run['job']['args'].index('--registration-sha256')+1]==a.registration_sha256 and
              pointer['request_sha256']==a.registration_sha256 and
              run['outputs']['source_path_progress.json']['sha256']==reg['pointer_sha256'],'Different completed prefix')
        indices=sorted(map(int,pointer['nodes']))
        check(indices==list(range(reg['accepted_count'])) and 0<len(indices)<145 and
              reg['allowed_shell'] in (632,633) and pointer['physical_model']['A']==reg['control_rows_sha256'] and
              pointer['physical_model']['W']==reg['allowed_frame_sha256'],'Different real path length or allowed space')
        paths={'source_path_progress.json'}
        for record in pointer['candidates'].values():
            paths.add('path_objects/'+record['state'])
            if record.get('entry'):paths.add('path_objects/'+record['entry'])
        for node in pointer['nodes'].values():
            paths.update('path_objects/'+node[key] for key in ('summary','detail'))
        for name in run['outputs']:
            path=Path(name)
            if ((path.parts[0]=='materials' and path.suffix=='.npz') or
                (name.startswith(('source_step_','physical_','node_time_')) and path.suffix=='.json')):
                paths.add(name)
        for name in sorted(paths):
            path=Path(name)
            check(not path.is_absolute() and '..' not in path.parts,'Invalid prefix member')
            target=a.out/path
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(member(z,run,name))

def execute(a, reg, owner):
    import contact_resume_4f20805d as frozen_module
    normal_freeze=frozen_module.freeze
    original_restore=owner.restore
    target=owner.execute if hasattr(owner,'execute') else owner.run
    applied=False
    with ExitStack() as stack:
        def restore(_, original_file=None):
            if original_file is not None:check(digest(original_file)==digest(owner.__file__),'Different history entry')
            restore_path(a,reg)
        owner.restore=restore
        stack.callback(setattr,owner,'restore',original_restore)
        def after_freeze(root, manifest):
            nonlocal applied
            pair=normal_freeze(root,manifest)
            if sys._getframe(1).f_code is not target.__code__:
                return pair
            check(not applied,'The path installed its material frame twice')
            applied=True
            directory=str(pair[0])
            # Mirror the producer's next sys.path.insert before importing modules that use its frozen shell.
            sys.path.insert(0,directory)
            try:
                import contact_held_source_event_continuation_4f20805d as events
                from contact_639_chronological_chord_and_halfturn_4f20805d import ChronologicalSearch
                import contact_held_private_tile_transport_4f20805d as old_cache
                from contact_held_private_tile_descriptor_quota_4f20805d import attach
                from contact_held_rule_priority_disk_budget_4f20805d import RuleDiskBudget
                from contact_639_independent_source_geometry_4f20805d import IndependentGeometry
                from contact_source_predict_correct_4f20805d import ShellRule
                from contact_parent_stream_rule_4f20805d import StreamedShell
            finally:
                sys.path.remove(directory)
            original=events.advance
            def emit(row):
                with (a.out/'current_trials.jsonl').open('a',encoding='utf8') as out:
                    out.write(json.dumps(row,allow_nan=False)+'\n')
            search=ChronologicalSearch(original,emit)
            stack.callback(setattr,events,'advance',original)
            events.advance=search.advance
            allocation=RuleDiskBudget(a,reg,save,attach)
            secondary=IndependentGeometry(allocation,attach,a.grid_dir,save,stack.callback)
            secondary.install(ShellRule,StreamedShell,stack,a.out)
            stack.callback(setattr,old_cache,'attach',old_cache.attach)
            old_cache.attach=allocation.install
            return pair
        frozen_module.freeze=after_freeze
        stack.callback(setattr,frozen_module,'freeze',normal_freeze)
        result=target(a)
        check(applied,'The original physical path did not install its frozen shell')
        return result

def run(a):
    check(digest(a.resume)==a.resume_sha256 and digest(a.registration)==a.registration_sha256,'Changed physical registration')
    reg=json.loads(a.resume.read_bytes())
    name=reg['owner_module']
    check(name in OWNERS and OWNERS[name]==digest(BASE/'scripts'/(name+'.py')) and
          a.registration_sha256==reg['source_registration_sha256'],'Different original path program or registration')
    for path,expected in HELPERS.items():
        check(digest(BASE/'scripts'/path)==expected,'Different chronological helper '+path)
    owner=importlib.import_module(name)
    check(digest(owner.__file__)==OWNERS[name],'Different loaded path program')
    check(a.stage=='select','Unexpected numeric profile override for the registered history owner')
    return execute(a,reg,owner)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out','resume'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--resume-sha256',required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    args=parser.parse_args()
    try:sys.exit(run(args))
    except Exception as error:
        save(args.out/('failure_'+args.stage+'.json'),dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
