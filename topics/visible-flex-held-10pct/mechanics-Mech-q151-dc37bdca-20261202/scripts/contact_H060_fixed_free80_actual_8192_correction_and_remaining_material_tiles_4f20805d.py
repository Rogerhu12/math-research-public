"""Read the 80-degree 8192-angle correction and preserve its actual per-tile continuation state."""
from copy import copy
from hashlib import sha256
from io import BytesIO
import argparse
import json
from pathlib import Path
import re
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

BASE=Path(__file__).resolve().parents[1]
PREFIX='field/correct_8192/'
def check(test,msg):
    if not test:raise ValueError(msg)
def raw(x):return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
def digest(path):return sha256(Path(path).read_bytes()).hexdigest()
def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,separators=(',',':'),allow_nan=False)+'\n')

def inspect(z,p,owner,proof):
    names={f.filename:f for f in z.infolist() if not f.is_dir()}
    check(len(names)==sum(not f.is_dir() for f in z.infolist()),'Duplicate archive entry')
    files={n:dict(bytes=f.file_size,sha256=sha256(z.read(n)).hexdigest())
           for n,f in names.items() if n.startswith(PREFIX) and Path(n).suffix in ('.npz','.json')}
    check(all(Path(n).as_posix()==n and not Path(n).is_absolute() and '..' not in Path(n).parts for n in files),
          'Invalid correction record location')
    def read(name):return json.loads(z.read(name))
    def packed(name):
        with np.load(BytesIO(z.read(name)),allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            return m,{k:f[k].copy() for k in f.files if k!='metadata'}
    failure=read('failure_small.json') if 'failure_small.json' in names else None
    report=dict(actual_archive=p['actual_archive'],original_correction_request=p['original_request'],stop=failure,
                measured=None,proposals=[],trial_records=[],independent_sources=[],completion=None,
                new_path_controls=0,source_integrations_by_reader=0)
    if 'failure_small.json' in names:
        report['stop_member']=dict(bytes=names['failure_small.json'].file_size,sha256=sha256(z.read('failure_small.json')).hexdigest())
    if not files:return report,files
    run_name=PREFIX+'accepted.npz';m,values=packed(run_name)
    ident=m['identity'];x=values['x'];d=values['d'];g=values['gradient']
    base=proof['current_8192_cursor']['identity'];old_x=proof['complete_8192_rule']['actual']['x_sha256']
    check(ident['operator']==base['operator'] and (ident['A'],ident['W'])==(base['A'],base['W']) and
          ident['H0']==proof['physical_field']['frame']['H0'] and
          ident['origin']==base['origin'] and ident['source']==base['source'] and ident['original_x']==old_x and
          ident['source_kernel']==base['kernel'] and ident['original_gradient']==proof['complete_8192_rule']['shell_gradient']['raw_sha256'] and
          (raw(x),raw(d),raw(g))==(m['x'],m['d'],m['g']) and x.shape==g.shape==(4203,) and d.shape==(2,) and
          np.all(d==0.) and np.isfinite(x).all() and np.isfinite(g).all(),'Different accepted 4197-direction correction')
    pointer=read(PREFIX+'accepted.json');f=m['field'];step=m['step']
    check(type(step) is int and step>=0 and pointer['step']==step and pointer['member']==files[run_name]['sha256'] and
          pointer['x']==m['x']==f['x_sha256'] and pointer['d']==m['d']==f['d_sha256'] and pointer['g']==m['g'] and
          f==pointer['field'] and f['operator_identity']==ident['operator'] and f['source_rule']=='g5t8192' and
          abs(f['shell_J']*1000-m['shell_Nmm'])<1e-8,'Different actual field pointer')
    check(step or (m['x']==old_x and m['g']==ident['original_gradient']),'Different original 8192 field')
    report['measured']=dict(step=step,field=f,x=m['x'],d=m['d'],g=m['g'],projected_total=m['projected'],member=files[run_name])
    if PREFIX+'response.json' in files:
        q=read(PREFIX+'response.json')
        check(q['iterate_sha256']==files[run_name]['sha256'] and (q['x'],q['d'])==(m['x'],m['d']) and
              q['field']==f and q['original']==proof['complete_8192_rule']['actual'] and
              q['new_history_nodes']==0 and q['source']=='g5t8192','Different final 8192 response')
        report['completion']=q
    for n in sorted(files):
        suffix=n[len(PREFIX):]
        pat=re.fullmatch(r'proposal_(\d+)\.npz',suffix)
        if pat:
            key,v=packed(n);i=int(pat.group(1))
            check(key['identity']['root']==ident and key['identity']['iteration']==i and
                  v['step'].shape==(4197,) and np.isfinite(v['step']).all() and key['payload']=={'step':raw(v['step'])},'Different numerical proposal')
            report['proposals'].append(dict(iteration=i,source=key['identity'],step=raw(v['step']),active=key['active_set'],
                                            shift=key['shift'],record=files[n]))
            continue
        pat=re.fullmatch(r'trial_(\d+)_(\d+)/independent/g5t8192/current_source_partial\.npz',suffix)
        if pat:
            k,v=packed(n);s=json.loads(k['identity'])
            expected=dict(base,x=s['x'],travel=s['travel'])
            check(s==expected and s['size']==4203 and s['tiles']==4436 and
                  set(v)=={'gradient','sums','peaks'} and v['gradient'].shape==(4203,) and v['sums'].shape==(3,) and
                  v['peaks'].shape==(3,2) and [raw(v[a]) for a in ('sums','gradient','peaks')]==k['payload'] and
                  type(k['next_tile']) is int and 0<k['next_tile']<=s['tiles'] and all(np.isfinite(a).all() for a in v.values()),
                  'Different independent 8192 scalar tile or source ownership')
            child=PREFIX+'trial_'+pat.group(1)+'_'+pat.group(2)+'.json'; decision=read(child) if child in files else None
            if decision:
                check(decision['source_cache']['relative_path']==suffix and decision['x']==s['x'] and
                      decision['d']==s['travel'] and decision['source_cache']['tiles']==s['tiles'] and
                      decision['source_cache']['x']==s['x'] and k['next_tile']==s['tiles'],'Different completed physical trial')
            report['trial_records'].append(dict(iteration=int(pat.group(1)),search_index=int(pat.group(2)),x=s['x'],
                d=s['travel'],done=k['next_tile'],total=s['tiles'],remaining=s['tiles']-k['next_tile'],
                payload=k['payload'],source_member=files[n],decision=decision))
            continue
        pat=re.fullmatch(r'(g[35]t4096)_tiles\.npz',suffix)
        if pat:
            tag=pat.group(1);key,v=packed(n);ss=key['identity']
            check(ss['group']==dict(root=ident,accepted=m['x'],check=tag) and ss['state_sha256']==[m['x']] and
                  key['payload']=={k:raw(a) for k,a in v.items()} and v['G'].shape==(1,4203) and
                  0<key['done']<=ss['schedule_length'],'Different independent final field')
            report['independent_sources'].append(dict(rule=tag,done=key['done'],total=ss['schedule_length'],record=files[n]))
    report['retained_files']=files
    return report,files

def run(a):
    from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download
    p=json.loads(a.request.read_bytes())
    check(digest(a.request)==a.request_sha and p['actual_archive']['archive_name']=='q151-extension-'+
          str(p['actual_archive']['run_id'])+'-1-'+p['original_job_name'],'Different original numerical archive')
    root=BASE/p['worker'][0]
    check(digest(root)==p['worker'][1],'Different original 8192 correction entry')
    check(digest(BASE/p['original_request'][0])==p['original_request'][1] and
          digest(BASE/p['original_job'][0])==p['original_job'][1],'Different original physical request')
    q=json.loads((BASE/p['original_request'][0]).read_bytes());worker=json.loads((BASE/p['original_job'][0]).read_bytes())
    proof=q['completed_8192'];path=BASE/proof['path']
    check(path.stat().st_size==proof['bytes'] and digest(path)==proof['sha256'],'Different complete original 8192 measurement')
    source=json.loads(path.read_bytes())
    check(worker['name']==p['original_job_name'] and worker['script']==root.name and
          worker['args'][worker['args'].index('--resume-sha256')+1]==p['original_request'][1],
          'Different original correction job')
    folder=a.grid_dir
    folder.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    archive=folder/'actual_8192_corrector.zip'
    archive_download(p['actual_archive'],archive)
    check(digest(archive)==p['actual_archive']['archive_sha256'] and archive.stat().st_size==p['actual_archive']['archive_bytes'],
          'Different actual 8192 archive bytes')
    with ZipFile(archive) as z:
        names=set(z.namelist())
        simple={n:dict(bytes=z.getinfo(n).file_size,sha256=sha256(z.read(n)).hexdigest(),original=json.loads(z.read(n)))
                for n in ('failure_small.json',PREFIX+'accepted.json',PREFIX+'response.json') if n in names}
        write(a.out/'original_8192_stop_and_retained_pointer.json',dict(actual_archive=p['actual_archive'],members=simple))
        result,files=inspect(z,p,worker,source)
    stage=result.get('completion')
    stop=result.get('stop')
    partial=[t for t in result['trial_records'] if t['remaining']>0]
    checks=[t for t in result['independent_sources'] if t['done']<t['total']]
    can_continue=bool(stop and stop['type']=='TimeoutError' and result['measured'] and
                      (partial or (stage and stage['stationary'] and checks)))
    result['can_continue_saved_material_tiles']=can_continue
    out=a.out/'measured_4197_8192_correction_and_signed_source_tiles.json'
    write(out,result)
    if not p['continue_original_on_an_unfinished_material_tile'] or not can_continue:return 0
    import importlib
    original=importlib.import_module(root.stem)
    child=copy(a);child.plan=BASE/worker['args'][worker['args'].index('--plan')+1].removeprefix('{task}/')
    child.resume=BASE/p['original_request'][0];child.resume_sha256=p['original_request'][1]
    child.plan_sha256=worker['args'][worker['args'].index('--plan-sha256')+1]
    child.cache=a.cache;child.kernel_cache_mib=float(worker['args'][worker['args'].index('--kernel-cache-mib')+1])
    child.tile_rings=int(worker['args'][worker['args'].index('--tile-rings')+1])
    check(digest(child.plan)==child.plan_sha256 and not hasattr(child,'checkpoint'),'Different physical 8192 controls')
    child.checkpoint=child.checkpoint_sha256=None
    def restore(real):
        check(real is child,'Different numerical replay destination')
        with ZipFile(archive) as z:
            for name,sp in files.items():
                b=z.read(name);check(len(b)==sp['bytes'] and sha256(b).hexdigest()==sp['sha256'],'Different restored '+name)
                dest=child.out/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
    with patch.object(original,'restore_checkpoint',restore):
        return original.run(child)

if __name__=='__main__':
    import os
    import sys
    # Keep the numerical dispatch used by the frozen original 4197-direction control.
    profile={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','BLIS_NUM_THREADS':'1',
             'MKL_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_SPR'}
    if any(os.environ.get(k)!=v for k,v in profile.items()):
        os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],dict(os.environ,**profile))
    import traceback
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('request','cache','grid-dir','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--request-sha',required=True);ap.add_argument('--minutes',type=float,default=270.)
    a=ap.parse_args()
    try:sys.exit(run(a))
    except Exception as exc:
        write(a.out/'stop_4197_8192_actual_correction.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4000:]))
        raise
