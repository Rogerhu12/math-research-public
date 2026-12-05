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
import subprocess
import sys
import traceback

BASE=Path(__file__).resolve().parents[1]
OWNERS={"contact_two_synchronous_histories_from_natural_A_4f20805d":"c5df379527de09e2ca81bb50ab1d6fd7156d1fcfd631b653eab152955f764eee","contact_H080_compliant_natural_A_first_return_4f20805d":"87d5fe66693d8c4858f3e90fc8d7c0c4beb463be9efe7f522c80052578a98058"}
HELPERS={"contact_639_chronological_chord_and_halfturn_4f20805d.py":"0103ea71ddfa5fe64203ed480f4fa98e0b86305c3b91620d1f9e5749bbad4ada","contact_held_639_recent_material_search_4f20805d.py":"1f61f4c689676a5f630a6c1df490ff1a6b46ce6fea7ef5b2bbb9c42b9c802ad0","contact_held_private_tile_capacity_4f20805d.py":"ae7610560dcdc9e1aba8b59de3af49cc29e8fac39392e8c8ae8fc39a2215ab58","contact_held_source_event_continuation_4f20805d.py":"f27992ce87a62ccca5d6ce10d877414f0ec427cd8ce5279f183954881a0a3b2a"}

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
              run['script_sha256'] in (OWNERS[reg['owner_module']],digest(__file__)) and
              run['job']['args'][run['job']['args'].index('--registration-sha256')+1]==a.registration_sha256 and
              pointer['request_sha256']==a.registration_sha256 and
              run['outputs']['source_path_progress.json']['sha256']==reg['pointer_sha256'],'Different completed prefix')
        indices=sorted(map(int,pointer['nodes']))
        check(indices==list(range(reg['accepted_count'])) and 0<len(indices)<145 and
              pointer['physical_model']['allowed_shell'] in (632,633),'Different real path length or allowed space')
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

def prepare_capacity(a, reg):
    output=sum(p.stat().st_size for p in a.out.rglob('*') if p.is_file())
    extrapolated=((max(output,reg['producer_output_bytes'])*145)+reg['accepted_count']-1)//reg['accepted_count']
    reserve=2*2**30+max(512*2**20,2*extrapolated,output+reg['zip_bytes'])
    free=shutil.disk_usage(a.grid_dir).free
    try:
        limit=resource.getrlimit(resource.RLIMIT_NOFILE)[0]
        used=len(os.listdir('/proc/self/fd'))
        enough=(limit==resource.RLIM_INFINITY or limit-used>=2218+1308+64)
    except (OSError,ValueError):
        limit=used=None;enough=False
    requested=min(a.kernel_cache_mib,22500.)
    a.kernel_cache_mib=requested if enough and free-reserve>=requested*2**20 else min(14000.,requested)
    save(a.out/'actual_material_cache_allowance.json',dict(requested_mib=requested,selected_mib=a.kernel_cache_mib,
         available_bytes=free,retain_free_bytes=reserve,physical_output_bytes=output,
         disk_budget_mib=a.kernel_cache_mib,fd_limit=limit,open_descriptors=used,reserved_descriptors=64))
    return reserve

def execute(a, reg, owner, plan, profile):
    import contact_resume_4f20805d as frozen_module
    normal_freeze=frozen_module.freeze
    original_restore=owner.restore
    applied=False
    with ExitStack() as stack:
        def restore(_):
            restore_path(a,reg)
        owner.restore=restore
        stack.callback(setattr,owner,'restore',original_restore)
        def after_freeze(root, manifest):
            nonlocal applied
            pair=normal_freeze(root,manifest)
            if sys._getframe(1).f_code is not owner.execute.__code__:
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
                from contact_held_private_tile_capacity_4f20805d import attach
            finally:
                sys.path.remove(directory)
            original=events.advance
            def emit(row):
                with (a.out/'current_trials.jsonl').open('a',encoding='utf8') as out:
                    out.write(json.dumps(row,allow_nan=False)+'\n')
            search=ChronologicalSearch(original,emit)
            stack.callback(setattr,events,'advance',original)
            events.advance=search.advance
            reserve=prepare_capacity(a,reg)
            stack.callback(setattr,old_cache,'attach',old_cache.attach)
            def with_capacity(stream,folder,budget,context,guard):
                return attach(stream,folder,budget,context,guard,reserve_bytes=reserve,fd_reserve=64)
            old_cache.attach=with_capacity
            return pair
        frozen_module.freeze=after_freeze
        stack.callback(setattr,frozen_module,'freeze',normal_freeze)
        result=owner.execute(a,plan,profile) if profile is not None else owner.execute(a)
        check(applied,'The original physical path did not install its frozen shell')
        return result

def run(a):
    check(digest(a.resume)==a.resume_sha256 and digest(a.registration)==a.registration_sha256,'Changed physical registration')
    reg=json.loads(a.resume.read_bytes());plan=json.loads(a.registration.read_bytes())
    name=reg['owner_module']
    check(name in OWNERS and OWNERS[name]==digest(BASE/'scripts'/(name+'.py')) and
          a.registration_sha256==reg['source_registration_sha256'],'Different original path program or registration')
    for path,expected in HELPERS.items():
        check(digest(BASE/'scripts'/path)==expected,'Different chronological helper '+path)
    owner=importlib.import_module(name)
    check(digest(owner.__file__)==OWNERS[name],'Different loaded path program')
    if name=='contact_two_synchronous_histories_from_natural_A_4f20805d':
        check(a.stage=='select','Unexpected numerical profile for this physical owner')
        return execute(a,reg,owner,plan,None)
    profiles=owner.profiles
    source=BASE/plan['pad_profile']
    check(digest(source)==plan['pad_profile_sha256'] and
          digest(profiles.__file__)==plan['implementations'][Path(profiles.__file__).name],'Changed pad profile')
    profile=json.loads(source.read_bytes())
    if a.stage=='probe':return profiles.probe(a,profile)
    if a.stage=='execute':return execute(a,reg,owner,plan,profile)
    for label,overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                           ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                           ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):env.pop(key,None)
        env.update(overrides)
        for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):env[key]='1'
        args=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',label]
        rc=subprocess.run([*args,'--stage','probe'],env=env).returncode
        if rc not in (0,3):return rc
        if rc==0:return subprocess.run([*args,'--stage','execute'],env=env).returncode
    raise ValueError('No matching registered fingertip weights')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out','resume'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--resume-sha256',required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=22500.)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    args=parser.parse_args()
    try:sys.exit(run(args))
    except Exception as error:
        save(args.out/('failure_'+args.stage+'.json'),dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
