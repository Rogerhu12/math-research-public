"""Read the original two-pressure archive and continue a genuinely interrupted 4096-angle calculation."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import traceback
from types import FunctionType
from zipfile import ZipFile

DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    e=os.environ.copy();e.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],e)

import numpy as np

import contact_H060_fixed80_4197_shared_trials_4f20805d as old
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archives

save=old.save
BASE=old.BASE
OWNER='ac2e9c9d518aed0ebd6cbdd6533290ef7af7768aa97340e446a55e973636a344'


def sha(data):
    return sha256(data).hexdigest()


def file_document(spec):
    raw=(BASE/spec[0]).read_bytes()
    old.check(sha(raw)==spec[1],'Different original producer input '+spec[0])
    return json.loads(raw)


def inspect_group(z,prefix):
    name=prefix+'/candidates.npz'
    if name not in z.namelist():
        return None
    with np.load(BytesIO(z.read(name)),allow_pickle=False) as f:
        meta=json.loads(f['metadata'].item())
        vectors=f['vectors']; parents=f['parents']
        old.check(meta['payload']==dict(vectors=old.raw(vectors),parents=old.raw(parents)) and
                  vectors.shape==(len(parents),4197) and parents.tolist() in ([-1,-1,-1],[-1,-1,-1,0,0]) and
                  np.isfinite(vectors).all() and meta['identity']['progress_parent']==prefix.split('joint_trials_')[-1],
                  'Changed original trial directions or parent order')
    output=dict(parent=meta['identity']['progress_parent'],candidate_member_sha256=sha(z.read(name)),
                candidate_count=len(parents),parents=parents.tolist(),operator=meta['identity']['operator'],
                parent_projected_gradient=meta['identity']['g'])
    target=prefix+'/actual_tiles.npz'
    if target not in z.namelist():
        return output
    data=z.read(target)
    with np.load(BytesIO(data),allow_pickle=False) as f:
        record=json.loads(f['metadata'].item())
        ident=record['identity']
        check=old.check
        check(ident['group']==meta['identity'] and
              0<=record['done']<=ident['schedule_length'] and
              len(ident['state_sha256'])==len(parents) and ident['source']['nt']==4096 and
              ident['source']['order']==5 and f['G'].shape==(len(parents),4203) and
              all(old.raw(f[k])==v for k,v in record['payload'].items()),
              'Different true material trial prefix')
        output.update(archive_member=target,archive_member_sha256=sha(data),done=record['done'],
                      total=ident['schedule_length'],candidate_fields=ident['state_sha256'],
                      payload_sha256=record['payload'])
    return output


def run(a):
    check=old.check
    check(old.digest(a.plan)==a.plan_sha256 and old.digest(a.resume)==a.resume_sha256 and
          old.digest(old.__file__)==OWNER and
          old.digest(archives.__file__)=='593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491',
          'Different original joint-pressure entry, archive reader or request')
    plan=json.loads(a.resume.read_bytes())
    spec=plan['archive']
    job=file_document(plan['producer_job'])
    source_request=file_document(plan['producer_request'])
    prior=file_document(plan['physical_ancestor'])
    first=job['script']==Path(old.__file__).name
    check((first and plan['physical_ancestor']==plan['producer_request']) or
          (job['script']==Path(__file__).name and source_request['physical_ancestor']==plan['physical_ancestor']),
          'Different source entry or original archived physical contract')
    check(old.digest(BASE/'scripts'/job['script'])==plan['producer_entry_sha256'],'Different numerical producer')
    argv=job['args']
    check(spec['archive_name']=='q151-extension-'+str(spec['run_id'])+'-1-'+job['name'] and
          argv[argv.index('--plan-sha256')+1]==prior['original_plan_sha256']==a.plan_sha256 and
          argv[argv.index('--resume-sha256')+1]==plan['producer_request'][1] and
          prior['producer_sha256']==OWNER and all(old.digest(BASE/'scripts'/k)==v for k,v in prior['implementations'].items()),
          'Different true-source continuation or incoming state')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    file=a.grid_dir/('original_'+str(spec['archive_id'])+'.zip')
    if not file.is_file() or file.stat().st_size!=spec['archive_bytes'] or old.digest(file)!=spec['archive_sha256']:
        archives.archive_download(spec,file)
    report=dict(archive=spec,parent_x=prior['x_sha256'],parent_state=prior['endpoint_sha256'],
                new_source_integrals_in_readback=0,continued=False)
    dest=a.out/'original_4197_actual_cursor.json'
    with ZipFile(file) as z:
        names=set(z.namelist())
        check(len(names)==len(z.namelist()),'Duplicate physical archive member')
        fail=json.loads(z.read('failure_small.json')) if 'failure_small.json' in names else None
        report['original_failure']=fail
        terminal=json.loads(z.read('field/terminal.json')) if 'field/terminal.json' in names else None
        report['actual_terminal_stage']=None if terminal is None else terminal['stage']
        groups=[inspect_group(z,n.rsplit('/',1)[0]) for n in sorted(names)
                if n.startswith('field/joint_trials_') and n.endswith('/candidates.npz')]
        report['original_trial_groups']=groups
        if 'field/progress.json' not in names:
            report['status']='No numerical field in this original archive'
            save(dest,report)
            return 0
        data=z.read('field/progress.json');p=json.loads(data)
        obs=p['observed']
        state=z.read('field/'+p['file'])
        check(sha(state)==p['state_sha256'] and p['rule']=='g5t4096' and
              obs['operator_identity']==prior['operator'] and p['model_contract']['allowed']==[4185,4197] and
              p['model_contract']['coordinates']==[4191,4203] and p['d_sha256']==prior['d_sha256'],
              'Different physical checkpoint')
        with np.load(BytesIO(state),allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            check(old.raw(f['x'])==p['x_sha256'] and old.raw(f['d'])==p['d_sha256'] and not np.any(f['d']) and
                  f['x'].shape==(4203,) and meta['model_contract']==p['model_contract'] and
                  meta['origin']==p['origin'] and meta['observed']==obs,'Changed actual shell field or fixed gap')
        gradient='field/saved_g5_'+p['x_sha256']+'.npz'
        if gradient in names:
            raw=z.read(gradient)
            with np.load(BytesIO(raw),allow_pickle=False) as f:
                m=json.loads(f['metadata'].item())
                check(f['gradient'].shape==(4203,) and old.raw(f['gradient'])==m['g'] and
                      m['x']==p['x_sha256'] and m['owner']==prior['operator'] and
                      abs(m['Nmm']-1000*obs['shell_J'])<2e-8,'Different original current 4096-angle derivative')
            report['shell_gradient']=dict(member=gradient,sha256=sha(raw),raw_sha256=m['g'])
        report.update(endpoint=p['state_sha256'],x=p['x_sha256'],d=p['d_sha256'],
                      progress_sha256=sha(data),actual=obs)
        if terminal and terminal['stage']=='complete':
            spectrum=z.read('field/spectrum.json')
            check(terminal['endpoint_sha256']==p['state_sha256'] and terminal['final']==obs and
                  sha(spectrum)==terminal['spectrum_sha256'],'Incomplete terminal source spectrum')
            report['status']='Original source, peaks and spectrum complete'
            report['complete_summary']=dict(spectrum=terminal['spectrum_head'],face_grid=terminal['face']['grid'])
            save(dest,report)
            return 0
        if not fail or fail.get('error')!='TimeoutError' or 'shell_gradient' not in report:
            report['status']='Read original stopping evidence; numerical continuation not established'
            save(dest,report)
            return 0
        start=json.loads(z.read('received_search_start.json'))
        check(start['registration_sha256']==plan['producer_request'][1] and start['operator']==prior['operator'] and
              start['restored_source_tiles']==4436,'Different accepted source history')
        if first:
            check(start['endpoint']==prior['endpoint_sha256'] and start['x']==prior['x_sha256'] and
                  start['true_shell_gradient']==prior['raw_material_gradient'],'Different incoming original field')
        else:
            receipt=json.loads(z.read('original_4197_actual_cursor.json'))
            check(receipt['archive']==source_request['archive'] and receipt['continued'] and
                  start['endpoint']==receipt['endpoint'] and start['x']==receipt['x'] and
                  start['true_shell_gradient']==receipt['shell_gradient']['raw_sha256'],'Different prior restart')
        unchanged=(p['state_sha256']==start['endpoint'] and first and
            all(k in names and sha(z.read(k))==v for k,v in prior['members'].items()
                if k.startswith('field/joint_trials_')) and
            not any(n.startswith('field/joint_trials_') and n not in prior['members'] for n in names))
        if unchanged and terminal is None:
            report['status']='Original field and all registered trial arrays unchanged; inspect stopping evidence'
            save(dest,report)
            return 0
        for name in ('initial.json','reference/frame.json','screen/g5t4096.npz'):
            check(sha(z.read(name))==prior['members'][name],'Different retained physical frame or original screen')
        summary=json.loads(z.read('phase_comparison.json'))
        check(summary['producer_sha256']==old.ORIGINAL_PRODUCER and summary['plan_sha256']==a.plan_sha256 and
              summary['origin']['index']==16 and summary['origin']['theta_deg']==80,
              'Different fixed-gap 80 degree problem')
        for name in names:
            pp=Path(name)
            if pp.is_absolute() or '..' in pp.parts or pp.suffix not in ('.json','.npz'):
                continue
            if name in ('phase_comparison.json','initial.json') or pp.parts[0] in ('field','screen','reference'):
                target=a.out/pp;target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(z.read(name))
    report.update(status='Continue from the original accepted 4096-angle field and material trial arrays',continued=True)
    save(dest,report)
    print('ORIGINAL_4197_ACTUAL_CURSOR '+json.dumps(report,separators=(',',':'),allow_nan=False),flush=True)
    save(a.out/'received_search_start.json',dict(registration_sha256=a.resume_sha256,endpoint=report['endpoint'],
         x=report['x'],true_shell_gradient=report['shell_gradient']['raw_sha256'],operator=prior['operator'],
         restored_source_tiles=4436,source_archive=spec['archive_sha256']))
    def already_restored(_):
        check(old.digest(a.out/'field/progress.json')==report['progress_sha256'] and
              old.digest(a.out/gradient)==report['shell_gradient']['sha256'],'Different restored current field')
    fn=old.run
    original=FunctionType(fn.__code__,dict(fn.__globals__,restore=already_restored),fn.__name__,fn.__defaults__,fn.__closure__)
    return original(a)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','cache','grid-dir'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--resume',type=Path);p.add_argument('--resume-sha256')
    p.add_argument('--tile-rings',type=int,default=2);p.add_argument('--kernel-cache-mib',type=float,default=6500.);p.add_argument('--minutes',type=float,default=270.)
    a=p.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):p.error('Incomplete actual partial archive registration')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-2200:]));raise
