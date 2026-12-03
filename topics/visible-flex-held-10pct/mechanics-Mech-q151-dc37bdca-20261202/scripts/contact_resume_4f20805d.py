"""Resume a timed-out mean-pose cycle with its original executable and coefficient history."""
import argparse
import fcntl
import hashlib
import gzip
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
MANIFEST = BASE/'parameters/contact_resume_parents_4f20805d.json'
# Transitive local imports used when the original Q151Geometry constructs/evaluates
# SharedJetQuintic, the cap polynomials and their conversions. CLI-only imports
# of unrelated curve regenerators are not part of these calls.
UPSTREAM = (
    'smallcut_c2_representative.py','smallcut_center_lift.py','resume_a1252693/geometry/phase_mesh.py',
    'resume_605683e0/q20/regular_closed_mesh.py','resume_605683e0/q20/regular_tensor_cap.py',
    'resume_605683e0/q20/regular_tensor_certificate.py','resume_605683e0/q20/regular_cap_certify.py',
    'resume_605683e0/q20/regular_cap_darboux.py','resume_605683e0/q20/new_metric_cut.py',
    'resume_605683e0/q20/new_metric_dn.py','resume_605683e0/q20/resume.py','resume_605683e0/q20/metric_384.py',
    'geometry_605683e0_cone/full_branch.py','geometry_605683e0_cone/physical_worker.py',
)


def check(value, message):
    if not value:
        raise ValueError(message)


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def raw(a):
    return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def save(path, doc):
    p = path.with_name(path.name+'.tmp')
    p.write_text(json.dumps(doc, indent=2, allow_nan=False)+'\n')
    p.replace(path)


def freeze(tmp, manifest):
    repo = Path(subprocess.check_output(['git','-C',BASE,'rev-parse','--show-toplevel'], text=True).strip())
    git = ['git','-C',repo]
    commit = manifest['source_commit']
    if subprocess.run([*git,'cat-file','-e',commit+'^{commit}'],stderr=subprocess.DEVNULL).returncode:
        subprocess.run([*git,'fetch','--no-write-fetch-head','--no-tags','--depth=1',
                        '--filter=blob:none','origin',commit],check=True)
    actual = subprocess.check_output([*git,'rev-parse',commit+'^{commit}'],text=True).strip()
    check(actual==commit,'Frozen Git commit differs')
    rel = BASE.relative_to(repo)
    names = [str(rel/name) for name in manifest['source_files_sha256']]
    names.extend(str(rel.parent/'scripts'/name) for name in UPSTREAM)
    tree = tmp/'frozen'
    pack = tmp/'source.tar'
    subprocess.run([*git,'archive','--format=tar','-o',pack,commit,'--',*names],check=True)
    with tarfile.open(pack) as archive:
        for path in names:
            info = archive.getmember(path)
            check(info.isfile(),'Non-regular frozen source '+path)
            dest = tree/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            with archive.extractfile(info) as src,dest.open('wb') as dst:
                shutil.copyfileobj(src,dst)
    frozen = tree/rel
    for name,h in manifest['source_files_sha256'].items():
        check(sha(frozen/name)==h,'Frozen solver source differs: '+name)
    upstream = {name:sha(frozen.parent/'scripts'/name) for name in UPSTREAM}
    return frozen/'scripts',upstream


def restore(tmp, manifest, parent, case, cache, archives):
    from contact_archive_audit_4f20805d import npy_hashes
    receipt = BASE/parent['run_receipt_path']
    check(sha(receipt)==parent['run_receipt_sha256'],'Parent receipt digest differs')
    official = json.loads(receipt.read_bytes())
    check((official['run_id'],official['attempt'],official['case'],official['source_sha'],
           official['solver_step'],official['source_recovery']) ==
          (manifest['run_id'],manifest['attempt'],case,manifest['source_commit'],'failure','success'),
          'Parent run identity differs')
    check(official['outputs']==parent['outputs'] and official['job']==parent['original_job'] and
          official['source_fields_sha256']==manifest['source_fields_sha256'],'Parent recipe or output table differs')
    for name,h in official['source_fields_sha256'].items():
        check(sha(cache/name)==h,'Recovered original field differs: '+name)
    archives = archives or tmp
    archives.mkdir(exist_ok=True,parents=True)
    bundle = archives/(str(parent['artifact_id'])+'.zip')
    if not bundle.is_file():
        downloader = BASE.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,downloader,'--out',archives,str(parent['artifact_id'])],check=True)
    check(bundle.stat().st_size==parent['artifact_bytes'] and sha(bundle)==parent['zip_sha256'],
          'Parent ZIP length or SHA-256 differs')
    origin = tmp/'parent'
    origin.mkdir()
    with ZipFile(bundle) as archive:
        names = [m.filename for m in archive.infolist() if not m.is_dir()]
        check(sorted(names)==sorted(official['outputs']),'Unexpected archive file list')
        for name,info in official['outputs'].items():
            check(Path(name).name==name,'Expected flat archive')
            content = archive.read(name)
            check(len(content)==info['bytes'] and hashlib.sha256(content).hexdigest()==info['sha256'],
                  'Parent member differs: '+name)
            if name=='states.npz':
                check(npy_hashes(content)==info['npy_raw_payload_sha256'],'Parent raw NPY payloads differ')
            (origin/name).write_bytes(content)
    run = json.loads((origin/'contact_run.json').read_bytes())
    check(run['request']==parent['wrapper_request'] and run['status']=='time budget exhausted' and
          run['stage']=='cycle' and run['loaded_count']==parent['loaded_count'] and run['releases_saved']==parent['releases_saved'],
          'Expected an interrupted genuine cycle at the declared complete state')
    return origin


def prefix(origin, child, parent, *, final=False):
    """Compare every old diagnostic and every old Cartesian/finger coordinate bit."""
    original = json.loads((origin/'cycle.json').read_bytes())
    n = parent['loaded_count']
    m=parent['releases_saved']
    check(len(original['states'])==n and len(original['releases'])==m and
          original['parameters']==parent['parameters'],'Parent metadata does not match manifest')
    with np.load(origin/'states.npz',allow_pickle=False) as old,np.load(child/'states.npz',allow_pickle=False) as new:
        saved = json.loads(new['metadata'].item())
        check(json.loads(old['metadata'].item())==original and saved['states'][:n]==original['states'] and saved['releases'][:m]==original['releases'] and
              saved['model_source_sha256']==original['model_source_sha256'] and
              saved['parameters']==original['parameters'],'Committed diagnostic or model prefix differs')
        check(int(old['checkpoint_version'])==int(new['checkpoint_version'])==2,'Checkpoint version differs')
        for key in ('x','d','theta_deg'):
            a,b = old[key],new[key][:n]
            check(a.shape==b.shape and a.dtype==b.dtype and raw(a)==raw(b),'Committed field prefix differs: '+key)
        for key in ('release_x','release_d','release_from_index','release_hand','release_rotvec_rad','release_shift_mm'):
            a,b=old[key],new[key][:m]
            check(a.shape==b.shape and a.dtype==b.dtype and raw(a)==raw(b),'Committed release field prefix differs: '+key)
        x,d,theta = new['x'],new['d'],new['theta_deg']
        rows = saved['states']
        step = parent['parameters']['step']
        ascending = np.linspace(0.,360.,round(360/step)+1)
        angles = np.r_[ascending,ascending[-2::-1]]
        check(len(rows)<=len(angles) and len(rows)>=n and
              x.shape==(len(rows),parent['n_shell_dofs']) and d.shape==(len(rows),2) and
              np.isfinite(x).all() and np.isfinite(d).all() and
              np.allclose(theta,angles[:len(rows)],rtol=0,atol=1.e-9),'Invalid physical loading path')
        if parent['parameters']['gap']=='fixed':
            check(np.count_nonzero(d)==0,'A fixed hand has nonzero finger coordinates')
        else:
            check(parent['parameters']['gap']=='compliant','Unknown original finger model')
            travel=np.array([[f['center_travel_mm'] for f in row['fingers']] for row in rows])
            check(np.array_equal(d,travel),'Saved elastic finger positions differ from the physical records')
        for i,row in enumerate(rows):
            direction = 'decreasing' if i and angles[i]<angles[i-1] else 'increasing'
            check(row['index']==i and row['direction']==direction and row['release'] is None and
                  abs(row['theta_deg']-angles[i])<=1.e-9 and row['stability_check'] is not None,
                  'Saved state index, direction, or attempted spectrum differs')
        if n<len(angles):
            check(abs(angles[n]-parent['next_theta_deg'])<=1.e-9 and parent['next_index']==n and m==0,
                  'Manifest next loading index or original release stage differs')
        else:
            check(n==len(angles) and parent['next_index'] is None and parent['next_theta_deg'] is None,
                  'An already complete loading path must not request another angle')
        release_plan=[]
        if len(rows)==len(angles) and not parent['parameters']['skip_release']:
            candidates={int(np.argmax([r['total_potential_J'] for r in rows])),
                        int(np.argmin([r['projected_amplitude_ratio'] for r in rows]))}
            for deg in (45.,90.,360.):
                indices=np.flatnonzero(np.isclose(angles,deg))
                if len(indices):
                    candidates.add(int(indices[0]))
            release_plan=[(i,hand) for i in sorted(candidates) for hand in ('waist','polar')]
        observed=[(int(r['from_index']),r['release']) for r in saved['releases']]
        check(observed==release_plan[:len(observed)],'Release schedule is not the frozen producer ordered prefix')

        if final:
            check(saved==json.loads((child/'cycle.json').read_bytes()),'Final JSON and NPZ metadata differ')
        links = []
        for i in range(n,len(rows)):
            links.append(dict(index=i,source_index=i-1,theta_deg=rows[i]['theta_deg'],direction=rows[i]['direction'],
                source_x_sha256=raw(x[i-1]),source_d_sha256=raw(d[i-1]),x_sha256=raw(x[i]),d_sha256=raw(d[i]),
                stationary=rows[i]['stationary'],stability_status=rows[i]['stability_status']))
        released = []
        for j,r in enumerate(saved['releases']):
            i = r['from_index']
            check(0<=i<len(rows) and r['release']==new['release_hand'][j] and i==new['release_from_index'][j],
                  'Release source and saved labels differ')
            released.append(dict(index=j,source_index=i,hand=r['release'],source_x_sha256=raw(x[i]),
                source_d_sha256=raw(d[i]),x_sha256=raw(new['release_x'][j]),d_sha256=raw(new['release_d'][j])))
        return dict(original_rows_unchanged=n,original_release_rows_unchanged=m,saved_rows=len(rows),saved_releases=len(saved['releases']),
                    remaining_release_plan=[dict(source_index=i,hand=hand) for i,hand in release_plan[len(observed):]],
                    planned_release_count=len(release_plan) if len(rows)==len(angles) else None,
                    added_release_rows=len(observed)-m,
                    verified_json_mirror=bool(final),continued_parent_links=links,release_parent_links=released,
                    original_inconclusive_spectrum_indices=[r['index'] for r in rows[:n] if r['stability_status']=='inconclusive'],
                    appended_inconclusive_spectrum_indices=[r['index'] for r in rows[n:] if r['stability_status']=='inconclusive'],
                    parent_last_index=n-1,parent_last_x_sha256=raw(x[n-1]),parent_last_d_sha256=raw(d[n-1]),
                    first_resumed_index=n if n<len(angles) else None,
                    first_resumed_theta_deg=float(angles[n]) if n<len(angles) else None,prefix_verified=True)


def replay(args):
    # New Python process: import the actual producer's modules before any diagnostic helpers.
    sys.path.insert(0,str(args.frozen))
    from contact_cycle_4f20805d import Contact,Experiment,FreeShell,Rotation,left_jacobian
    doc = json.loads((args.origin/'cycle.json').read_bytes())
    p = argparse.Namespace(**doc['parameters'])
    shell = FreeShell(args.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=args.grid_dir)
    contact = Contact(shell,p.contact_radial,p.contact_angular,p.radius)
    ex = Experiment(shell,contact,p)
    with np.load(args.origin/'states.npz',allow_pickle=False) as z:
        x,d = z['x'][-1],z['d'][-1]
    row = doc['states'][-1]
    sh,g = shell.energy_gradient(x)
    cp,cg,gd,moment,_ = contact.value(x,np.deg2rad(row['theta_deg']),d,p.penalty)
    spring=.5*p.finger_stiffness*float(d@d) if p.gap=='compliant' else 0.
    pieces = shell.strains(x)
    values = dict(membrane_J=pieces['membrane_J'],bending_J=pieces['bending_J'],
                  contact_J=cp/1000,finger_J=spring/1000,total_potential_J=(sh+cp+spring)/1000,drive_torque_Nm=moment/1000)
    check(all(np.isclose(values[k],row[k],rtol=2.e-7,atol=2.e-10) for k in values),
          'Frozen last-state energy or torque replay differs')
    projected=ex.W.T@(g+cg)
    if p.gap=='compliant':
        projected=np.r_[projected,gd+p.finger_stiffness*d]
    ginf = float(np.max(abs(projected)))
    A = ex.constraint_rows
    gauge = float(np.max(abs(A@x)/np.linalg.norm(A,axis=1)))
    proper = ex.pose_branch(x,p.end=='sync')['proper_pose']
    if not doc['releases']:
        check(ginf<=p.gtol and gauge<1.e-7 and proper and row['stationary'],'Last-state fixture/stationarity differs')
    else:
        # Completed loading has no new angular continuation anchored on its final row.
        # Preserve original stationarity labels and independently evaluate already saved releases.
        check(np.isfinite(ginf) and gauge<1.e-7 and proper==row['proper_pose'],'Complete-path final fixture replay differs')
    release_checks=[]
    with np.load(args.origin/'states.npz',allow_pickle=False) as archive:
        for j,rr in enumerate(doc['releases']):
            rx,rd=archive['release_x'][j],archive['release_d'][j]
            ri,kind=int(archive['release_from_index'][j]),str(archive['release_hand'][j])
            check(ri==rr['from_index'] and kind==rr['release'],'Released archive identity differs')
            rot,shift=archive['release_rotvec_rad'][j],archive['release_shift_mm'][j]
            check(np.array_equal(rot,rr['pose_increment_rotvec_rad']) and np.array_equal(shift,rr['pose_translation_mm']),
                  'Release pose coordinates differ')
            ru,rg=shell.energy_gradient(rx)
            rc=rs=0.;project=ex.W
            if kind=='waist':
                check(np.all(rd==0) and np.all(rot==0) and np.all(shift==0),'Waist release carries an unsupported fixture displacement')
                projected_release=project.T@rg
            else:
                check(kind=='polar','Unknown release hand')
                project=ex.Wrel
                rc,rcg,rcd,_,rstats=contact.value(rx,np.deg2rad(doc['states'][ri]['theta_deg']),rd,p.penalty,
                    Rotation.from_rotvec(rot).as_matrix(),shift)
                projected_release=project.T@(rg+rcg)
                if p.gap=='compliant':
                    rs=.5*p.finger_stiffness*float(rd@rd)
                    projected_release=np.r_[projected_release,rcd+p.finger_stiffness*rd]
                projected_release=np.r_[projected_release,(left_jacobian(rot).T@rstats['pose_moment_Nmm'])/30,
                                        rstats['pose_force_N']]
            pieces=shell.strains(rx)
            values_r=dict(membrane_J=pieces['membrane_J'],bending_J=pieces['bending_J'],contact_J=rc/1000,
                          finger_J=rs/1000,total_potential_J=(ru+rc+rs)/1000)
            check(all(np.isclose(values_r[k],rr[k],rtol=2.e-7,atol=2.e-10) for k in values_r),
                  'Stored release physical energy replay differs')
            rinf=float(np.max(abs(projected_release)))
            pose=ex.pose_branch(rx,p.end=='sync' and kind!='polar')['proper_pose']
            check(np.isfinite(rinf) and pose==rr['proper_pose'],'Stored release fixture replay differs')
            release_checks.append(dict(index=j,source_index=ri,release=kind,x_sha256=raw(rx),d_sha256=raw(rd),
                independent_grad_inf=rinf,native_grad_inf=rr['grad_inf_scaled'],native_stationary=rr['stationary'],
                independent_stationary=bool(rinf<=p.gtol and pose),evaluated=values_r,proper=pose))
    save(args.replay_output,dict(index=row['index'],theta_deg=row['theta_deg'],direction=row['direction'],
        x_sha256=raw(x),d_sha256=raw(d),evaluated={k:float(v) for k,v in values.items()},
        value_differences={k:float(values[k]-row[k]) for k in values},
        grad_inf_scaled=ginf,stored_grad_inf_scaled=row['grad_inf_scaled'],normalized_fixture_residual=gauge,
        stored_spectrum=row['stability_check'],already_saved_releases=release_checks,new_optimization_performed=False))


def readbacks(out, child, final):
    with gzip.open(out/'readback.json.gz','rt') as stream:
        checkdoc = json.load(stream)
    records = checkdoc['records']
    counts = {'loaded':final['saved_rows'],'release':final['saved_releases']}
    expected = {(group,i) for group,n in counts.items() for i in range(n)}
    check(child['completed_readbacks']==child['planned_readbacks']==len(records)==len(expected) and
          {(r['group'],r['index']) for r in records}==expected and checkdoc['all_requested_fields_read'],
          'Original independent readback did not cover every stored field')
    check(checkdoc['cycle_sha256']==sha(out/'cycle.json') and checkdoc['state_archive_sha256']==sha(out/'states.npz'),
          'Final readback source differs from the completed run')
    with np.load(out/'states.npz',allow_pickle=False) as z:
        fields={'loaded':z['x'],'release':z['release_x']}
        for row in records:
            check(row['coefficient_raw_sha256']==raw(fields[row['group']][row['index']]),
                  'Readback field SHA differs')
    return dict(matched_fields=len(records),passed_discrete_2pct=sum(bool(r['passes_discrete_2pct']) for r in records))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case')
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path)
    parser.add_argument('--archive-dir',type=Path)
    parser.add_argument('--verify-only',action='store_true')
    for name in ('frozen','origin','replay-output'):
        parser.add_argument('--'+name,type=Path,help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.frozen:
        return replay(args)
    if not args.case or not args.out:
        parser.error('--case and --out are required')
    out = args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    manifest = json.loads(MANIFEST.read_bytes())
    parent = manifest['parents'][args.case]
    identity = dict(manifest_sha256=sha(MANIFEST),source_run=manifest['run_id'],case=args.case,
                    frozen_source=manifest['source_commit'],parent_receipt_sha256=parent['run_receipt_sha256'],
                    artifact_id=parent['artifact_id'],zip_sha256=parent['zip_sha256'],
                    parent_npz_sha256=parent['outputs']['states.npz']['sha256'],adapter_sha256=sha(Path(__file__)))
    audit_file = out/'contact_resume.json'
    with (out.parent/(out.name+'.resume.lock')).open('a') as lock, TemporaryDirectory() as temp:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        tmp = Path(temp)
        origin = restore(tmp,manifest,parent,args.case,args.cache,args.archive_dir)
        frozen,upstream = freeze(tmp,manifest)
        if audit_file.exists():
            check(json.loads(audit_file.read_bytes())['identity']==identity,'Output belongs to a different parent')
        else:
            check(not any(out.iterdir()),'A fresh or previously verified continuation directory is required')
            save(audit_file,dict(identity=identity,stage='verified parent'))
        if not (out/'states.npz').exists():
            check(json.loads(audit_file.read_bytes()).get('stage')=='verified parent',
                  'Missing progressed checkpoint; recover the latest verified child before continuing')
            for name in ('contact_run.json','cycle.json','trace.csv','states.npz'):
                target = out/name
                staging = out/(name+'.restore.tmp')
                shutil.copyfile(origin/name,staging)
                staging.replace(target)
        initial = prefix(origin,out,parent)
        replay_file = out/'contact_resume_parent_replay.json'
        subprocess.run([sys.executable,Path(__file__).resolve(),'--cache',args.cache,'--grid-dir',args.grid_dir,
                        '--frozen',frozen,'--origin',origin,'--replay-output',replay_file],check=True)
        audit = dict(identity=identity,stage='parent replay passed',initial=initial,
                     parent_replay_sha256=sha(replay_file),original_outputs=parent['outputs'],
                     source_files_sha256=manifest['source_files_sha256'],upstream_import_sha256=upstream,
                     verified_cached_fields=manifest['source_fields_sha256'])
        save(audit_file,audit)
        if args.verify_only:
            return 0
        substitutions = {'{cache}':str(args.cache.resolve()),'{grid}':str(args.grid_dir.resolve()),'{out}':str(out)}
        job = parent['original_job']
        command = [sys.executable,frozen/job['script'],*[substitutions.get(s,s) for s in job['args']]]
        audit['stage']='native continuation'
        save(audit_file,audit)
        result = subprocess.run(command)
        audit['final'] = prefix(origin,out,parent,final=True)
        audit['wrapper_exit_code'] = result.returncode
        child = json.loads((out/'contact_run.json').read_bytes())
        audit['wrapper_status'] = child['status']
        audit['stage'] = 'completed' if result.returncode==0 else 'checkpointed incomplete continuation'
        if result.returncode==0:
            check(child['status']=='completed' and audit['final']['saved_rows']==parent['planned_loaded_count'] and
                  audit['final']['saved_releases']==audit['final']['planned_release_count'],
                  'A successful wrapper did not finish all original states/readbacks')
            audit['readback'] = readbacks(out,child,audit['final'])
            from contact_complete_small_4f20805d import summarize
            audit['compact_completed_results']=summarize(out)
        save(audit_file,audit)
        return result.returncode


if __name__=='__main__':
    sys.exit(main())
