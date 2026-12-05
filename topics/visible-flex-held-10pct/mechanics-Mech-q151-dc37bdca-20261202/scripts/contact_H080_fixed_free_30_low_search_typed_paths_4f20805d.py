"""Continue the H080 fixed-finger first return using the measured 30-degree iterate."""
import argparse
import json
import os
import resource
import shutil
from pathlib import Path
import subprocess
import sys
import traceback

import contact_H080_fixed_free_natural_A_phase633_4f20805d as producer

profiles=producer.profiles
BASE,digest,require,publish=producer.BASE,producer.digest,producer.require,producer.publish

def restore(a):
    if a.resume is None:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    require(digest(a.resume)==a.resume_sha256,'Different hand history resume registration')
    reg=json.loads(a.resume.read_bytes())
    rr,pack=branch_archive(reg,a.grid_dir/'restart')
    with pack as z:
        pointer=json.loads(member(z,rr,'source_path_progress.json'))
        require(rr['script_sha256']==reg['original_script_sha256'] and rr['script_sha256'] in (digest(Path(producer.__file__)),digest(Path(__file__))) and pointer['request_sha256']==a.registration_sha256 and
                rr['outputs']['source_path_progress.json']['sha256']==reg['pointer_sha256'],'Different path or accepted candidate')
        paths={'source_path_progress.json'}
        for row in pointer['candidates'].values():
            paths.add('path_objects/'+row['state'])
            if row.get('entry'):paths.add('path_objects/'+row['entry'])
        for row in pointer['nodes'].values():
            for key in ('summary','detail'):paths.add('path_objects/'+row[key])
        for name in rr['outputs']:
            f=Path(name)
            if (f.parts[0]=='materials' and f.suffix=='.npz') or name.startswith(('source_step_','physical_')) and f.suffix=='.json':
                paths.add(name)
        for name in paths:
            f=Path(name)
            require(not f.is_absolute() and '..' not in f.parts,'Invalid history member')
            dest=a.out/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,rr,name))


def disk_budget(a):
    # Compute the remaining disk allowance after this run restored its actual physical inputs.
    reg=json.loads(a.resume.read_bytes())
    current_bytes=sum(p.stat().st_size for p in a.out.rglob('*') if p.is_file())
    # Use this fixture's measured first six nodes and all its preserved source files.
    extrapolated=(max(reg['producer_output_bytes'],current_bytes)*145+5)//6
    upload_reserve=max(512*2**20,2*extrapolated,current_bytes+reg['zip_bytes'])
    reserve=2*2**30+upload_reserve
    free=shutil.disk_usage(a.grid_dir).free
    try:
        soft=resource.getrlimit(resource.RLIMIT_NOFILE)[0];opened=len(os.listdir('/proc/self/fd'))
        enough_fd=soft==resource.RLIM_INFINITY or soft-opened>=2218+1308+64
    except (OSError,ValueError):
        soft=opened=None;enough_fd=False
    target=min(22500.,float(a.kernel_cache_mib))
    use_large=target>=22500. and free-reserve>=target*2**20 and enough_fd
    selected=target if use_large else min(14000.,target)
    a.kernel_cache_mib=selected
    publish(a.out/'actual_material_cache_allowance.json',dict(current_output_bytes=current_bytes,
        producer_output_bytes=reg['producer_output_bytes'], free_bytes_after_restore=free,
        projected_first_return_output_bytes=extrapolated, upload_checkpoint_reserve_bytes=upload_reserve,
        total_free_reserve_bytes=reserve, fd_count=opened, fd_soft=soft, reserved_descriptors=64,
        high_rule_fraction=.8, low_rule_fraction=.2, requested_mib=target, selected_mib=selected,
        high_rule_raw_payload_bytes_on_original_schedule=18817844928, larger_allowance_used=use_large))
    return reserve


def execute(a,registration,profile):
    import numpy
    import contact_H080_fixed_free50_phase_parent_4f20805d as chart
    from contact_held_639_low_rule_tangent_search_4f20805d import install as install_search
    search_file=BASE/'scripts'/'contact_held_639_low_rule_tangent_search_4f20805d.py'
    require(digest(Path(producer.__file__))=='ccfe393a0caae38645e77e3642090912979dae4da7fc4506a062933a8068021a' and
            digest(search_file)=='ab45b1251a293145c5d94f252f639a68b39a7b037d6c7b1e1b17d4200defe550', 'Different first-return or search implementation')
    ordinary_restore=producer.restore
    ordinary_chart=chart.install
    original_attach=None
    cache_module=None
    original_advance=None
    event_module=None

    def with_search(*args,**kwargs):
        nonlocal original_advance,event_module,cache_module,original_attach
        shell=ordinary_chart(*args,**kwargs)
        # The original execute calls chart.install after loading and validating the six frozen modules.
        import contact_held_source_event_continuation_4f20805d as events
        require(original_advance is None,'History chart was installed twice')
        import contact_held_private_tile_transport_4f20805d as original_cache
        import contact_held_private_tile_capacity_4f20805d as capacity_cache
        require(digest(Path(original_cache.__file__))=='79586ccbe6a657de07e3f136fa43eac46849de46e0a744b96ecf3c4e466299ac' and digest(Path(capacity_cache.__file__))=='ae7610560dcdc9e1aba8b59de3af49cc29e8fac39392e8c8ae8fc39a2215ab58','Different material tile transport')
        reserve=disk_budget(a)
        cache_module=original_cache;original_attach=original_cache.attach
        def attach(stream,folder,budget,context,guard):
            return capacity_cache.attach(stream,folder,budget,context,guard,reserve_bytes=reserve,fd_reserve=64)
        original_cache.attach=attach
        event_module=events
        original_advance=events.advance
        def advance(control,predictor,fine,previous,native,theta_deg,index,*rest,**options):
            def emit(row):
                with (a.out/'low_rule_search.jsonl').open('a',encoding='utf8') as out:
                    out.write(json.dumps(dict(index=index,**row),allow_nan=False)+'\n')
            install_search(control,emit)
            return original_advance(control,predictor,fine,previous,native,theta_deg,index,*rest,**options)
        events.advance=advance
        return shell
    chart.install=with_search
    producer.restore=restore
    try:
        return producer.execute(a,registration,profile)
    finally:
        producer.restore=ordinary_restore
        chart.install=ordinary_chart
        if original_advance is not None:event_module.advance=original_advance
        if original_attach is not None:cache_module.attach=original_attach


def main(a):
    require(digest(a.registration)==a.registration_sha256,'Different physical history registration')
    reg=json.loads(a.registration.read_bytes())
    base=BASE/reg['pad_profile']
    require(digest(base)==reg['pad_profile_sha256'] and digest(Path(profiles.__file__))==
            reg['implementations'][Path(profiles.__file__).name],'Different actual fingertip runtime')
    profile=json.loads(base.read_bytes())
    if a.stage=='probe':return profiles.probe(a,profile)
    if a.stage=='execute':return execute(a,reg,profile)
    for name,overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                           ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                           ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):env.pop(key,None)
        env.update(overrides)
        for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):env[key]='1'
        argv=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',name]
        rc=subprocess.run([*argv,'--stage','probe'],env=env).returncode
        if rc not in (0,3):return rc
        if rc==0:return subprocess.run([*argv,'--stage','execute'],env=env).returncode
    raise ValueError('No matching originally measured fingertip weights')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=7500.)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select');parser.add_argument('--profile',default='selection')
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Provide the resume path and SHA together')
    try:sys.exit(main(a))
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True)
        publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-5200:]))
        raise
