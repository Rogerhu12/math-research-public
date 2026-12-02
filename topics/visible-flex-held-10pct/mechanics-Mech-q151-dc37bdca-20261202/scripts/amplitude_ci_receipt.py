"""Publish small engineering receipts; physical arrays remain Actions artifacts."""
import argparse,datetime,hashlib,json,os,re,shutil,subprocess,tempfile,time
from pathlib import Path

def command(*a,check=True,env=None):
    return subprocess.run(a,check=check,text=True,stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT,env=env)

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def stage_sealed_cycle(out,states,dest,case,level,run,source,label):
    """Read a sealed bundle without changing any member; publish separate derived tables."""
    root=out.resolve().parent
    if out.resolve()!=root/'out' or states.resolve()!=root/'states':
        raise ValueError('Unexpected native segment bundle layout')
    sealed=root/'segment.json'
    if not sealed.is_file() or sealed.stat().st_size>=99000:
        raise ValueError('Missing or oversized sealed native segment manifest')
    raw=sealed.read_bytes();segment=json.loads(raw)
    cfg=segment.get('settings') or {}
    schema=segment.get('schema')
    if (schema not in (1,2) or str(segment.get('run_id'))!=run or
            segment.get('workflow_commit')!=source or cfg.get('case')!=case or cfg.get('level')!=level or
            not re.fullmatch(r'[a-f0-9]{40}',segment.get('numerical_source','')) or
            not re.fullmatch(r'[a-f0-9]{64}',segment.get('fingerprint',''))):
        raise ValueError('Sealed native segment identity differs from this worker')
    declared=segment.get('files_sha256') or {}
    def members():
        items=sorted(out.glob('*.json'))+sorted(states.glob('*.npy'))
        if schema==2:
            items+=sorted((root/'quadrature').glob('*'))
            if (root/'phase_migration.json').is_file():
                items.append(root/'phase_migration.json')
        return [path for path in items if path.is_file()]
    relative={str(path.resolve().relative_to(root)):path for path in members()}
    if set(relative)!=set(declared):
        raise ValueError('Sealed native segment file set changed')
    def verify():
        if {str(path.resolve().relative_to(root)) for path in members()}!=set(declared):
            raise ValueError('Sealed native segment file set changed during publication')
        if sealed.read_bytes()!=raw:
            raise ValueError('Sealed native segment manifest changed during publication')
        for name,path in relative.items():
            parts=Path(name).parts
            ordinary=len(parts)==2 and parts[0] in ('out','states')
            witness=schema==2 and len(parts)==2 and parts[0]=='quadrature'
            migration=schema==2 and parts==('phase_migration.json',)
            if (not (ordinary or witness or migration) or path.is_symlink() or
                    not re.fullmatch(r'[a-f0-9]{64}',declared[name]) or digest(path)!=declared[name]):
                raise ValueError('Sealed native segment member differs: '+name)
    verify()
    journals=list(out.glob(f'{case}_{level}_serial_s*_checkpoint.json'))
    if len(journals)!=1:
        raise ValueError('Expected one sealed native trajectory')
    journal=json.loads(journals[0].read_bytes())
    entries=journal.get('steps') or []
    if (journal.get('fingerprint')!=segment['fingerprint'] or
            (journal.get('recipe') or {}).get('numerical_source_commit')!=segment['numerical_source'] or
            len(entries)!=segment.get('accepted_entries') or not entries or
            entries[-1].get('entry_sha256')!=segment.get('last_entry_sha256')):
        raise ValueError('Sealed trajectory and segment manifest differ')
    if schema==2:
        from amplitude_exact_axes_bridge_c813950b import CERTIFICATE, ARCHIVE
        certificate_name='quadrature/'+CERTIFICATE
        archive_name='quadrature/'+ARCHIVE
        if certificate_name not in declared or archive_name not in declared:
            raise ValueError('Sealed native quadrature witness is incomplete')
        certificate=json.loads((root/certificate_name).read_bytes())
        metadata=certificate.get('native_quadrature') or {}
        witness=dict(npz_sha256=declared[archive_name],
                     integration_sha256=metadata.get('integration_sha256'),
                     peak_rule_sha256=metadata.get('peak_rule_sha256'))
        if (certificate.get('npz_sha256')!=declared[archive_name] or
                witness!=segment.get('grid_witness') or
                any(not isinstance(value,str) or not re.fullmatch(r'[a-f0-9]{64}',value)
                    for value in witness.values())):
            raise ValueError('Sealed quadrature witness and segment identity differ')
        migration_hash=segment.get('phase_migration_sha256')
        has_migration='phase_migration.json' in declared
        transitions=journal.get('numerical_source_transitions') or []
        if (bool(transitions)!=has_migration or
                (migration_hash and (not has_migration or migration_hash!=declared['phase_migration.json']))):
            raise ValueError('Sealed phase migration membership differs')
        if has_migration:
            # Later segments inherit the epoch witness without repeating the source change.
            if json.loads((root/'phase_migration.json').read_bytes())!=transitions[-1]:
                raise ValueError('Sealed phase migration and trajectory lineage differ')
    prefix=journals[0].name.removesuffix('_checkpoint.json')
    source_json=[journals[0]]
    for leg in {entry['branch'] for entry in entries}:
        if leg not in ('forward','reverse'):
            raise ValueError('Unexpected sealed trajectory direction')
        source_json.append(out/(prefix+'_'+leg+'.json'))
    reader=Path(__file__).with_name('amplitude_serial_small_epochs_c813950b.py')
    if digest(reader)!='2d5e1ad16e7cd4cf2a86514bf06ea4d7ec2e3d9788f696e66883ddde59c61cda':
        raise ValueError('Sealed native table reader differs from verified source')
    from amplitude_serial_small_epochs_c813950b import summarize
    derived={}
    with tempfile.TemporaryDirectory(prefix='q151-sealed-scalar-view-') as temporary:
        staging=Path(temporary)
        for path in source_json:
            key='out/'+path.name
            if key not in declared or digest(path)!=declared[key]:
                raise ValueError('Native scalar input was not sealed')
            shutil.copyfile(path,staging/path.name)
        count=summarize(staging,case,level,run,label,'cycle')
        if count!=segment['accepted_entries'] or not (staging/'serial_native_accepted_small.json').is_file():
            raise ValueError('Derived table omits accepted sealed steps')
        outputs=list(staging.glob('serial_native_*_small.json'))
        for path in outputs:
            if path.stat().st_size>=99000:
                raise ValueError('Derived native scalar table exceeds the small-file bound')
            derived['post_seal/'+path.name]=digest(path)
        verify()
        (dest/'post_seal').mkdir(parents=True,exist_ok=True)
        for path in outputs:
            shutil.copyfile(path,dest/'post_seal'/path.name)
    (dest/'segment.json').write_bytes(raw)
    seal_hash=hashlib.sha256(raw).hexdigest()
    metadata=dict(status='sealed_bundle_verified_and_read_only',segment_schema=schema,segment_sha256=seal_hash,
                numerical_source=segment['numerical_source'],fingerprint=segment['fingerprint'],
                accepted_entries=segment['accepted_entries'],sealed_members_verified=len(declared),
                scalar_reader_sha256=digest(reader),derived_files_sha256=derived,
                source_files_sha256={'out/'+path.name:declared['out/'+path.name] for path in source_json},
                note='Original sealed out tables remain unchanged; final derived views are in post_seal.')
    return metadata,{'segment.json':seal_hash,**derived}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--stage',choices=['start','progress','finish'],required=True)
    p.add_argument('--case',required=True);p.add_argument('--level',required=True)
    p.add_argument('--mode',required=True);p.add_argument('--label')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--states',type=Path,required=True)
    a=p.parse_args()
    task=Path(__file__).resolve().parents[1]
    run=os.environ['GITHUB_RUN_ID'];source=os.environ['GITHUB_SHA']
    label=a.label or a.case+'-'+a.level+'-'+a.mode
    if not re.fullmatch(r'[A-Za-z0-9_.-]+',label):
        raise ValueError('unsafe receipt label')
    if a.stage=='progress' and run=='46933018738' and label=='fold-H150-a30-P-F24-L12x16':
        try:
            from amplitude_oneoff_selfcheck_c813950b import maybe_run
            maybe_run(a.out,a.states,label)
        except Exception as err:
            # Optional software verification must never interrupt frozen mechanics.
            print(json.dumps(dict(event='software_check_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    if (a.stage in ('progress','finish') and run=='46933018738'
            and label=='fold-H150-a30-P-F24-L12x16'):
        try:
            helper=Path(__file__).with_name('amplitude_oneoff_continuation_checks_c813950b.py')
            raw=helper.read_bytes()
            blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
            if blob!='7dce98a40269f4981393953c18fb896a213c1a4a':
                raise ValueError('continuation check hook differs from the reviewed Git blob')
            from amplitude_oneoff_continuation_checks_c813950b import maybe_run as continuation_checks
            continuation_checks(a.out,a.states,label)
        except Exception as err:
            print(json.dumps(dict(event='continuation_software_check_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    backup=None
    if (a.stage in ('progress','finish') and a.mode=='fold' and run=='46933018738'
            and source=='a5632ad25713a7e468e27670ed8d2e791af59671'
            and os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_JOB')=='fold'
            and os.environ.get('GITHUB_REPOSITORY')=='Rogerhu12/math-research-public'
            and re.fullmatch(r'fold-H150-a(?:30|45|60|90)-P-F24-L(?:12x16|24x32)',label)):
        try:
            helper=Path(__file__).with_name('amplitude_fold_log_checkpoint_c813950b.py')
            verified='2cef677066f8b17db5305c2592bac431f36b92eb9202426dffc92a4ade02f32a'
            if digest(helper)!=verified:
                raise ValueError('the executed backup implementation differs from the verified one')
            from amplitude_fold_log_checkpoint_c813950b import publish
            count=publish(a.out,a.states,label)
            backup=dict(status='verified_incremental_backup_completed',new_unique_fields=count,
                        tested_helper_sha256=verified)
        except Exception as err:
            backup=dict(status='not_completed',error_type=type(err).__name__)
            print(json.dumps(dict(event='historical_fold_backup_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    if (a.stage in ('progress','finish') and run=='46938303361' and a.mode=='fixed'
            and label=='H150-h060-P-F24-L12x16-S32-a30-native-recovery'):
        try:
            helper=Path(__file__).with_name('amplitude_oneoff_saved_readback_c813950b.py')
            verified='15da4d505143218bf60f4cd05266cb23065458b464b7eb57ab17fedfd9fb7477'
            if digest(helper)!=verified:
                raise ValueError('saved-field reader hook differs from reviewed source')
            from amplitude_oneoff_saved_readback_c813950b import maybe_saved_readback
            maybe_saved_readback(a)
        except Exception as err:
            print(json.dumps(dict(event='optional_saved_readback_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    if (a.stage in ('progress','finish') and run=='46938303361'
            and source=='ebf6a7ad69d49e404cdea196db470dff6f229060' and a.mode=='fixed'
            and label=='H150-h060-P-F24-L12x16-S32-a30-native-recovery'):
        try:
            helper=Path(__file__).with_name('amplitude_oneoff_cap_parameters_c813950b.py')
            raw=helper.read_bytes()
            blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
            if blob!='f4bbe52278fd4f45f5a5afaab146c7abbb0659dd':
                raise ValueError('cap rule witness hook differs from the reviewed Git blob')
            from amplitude_oneoff_cap_parameters_c813950b import maybe_capture
            maybe_capture(a)
        except Exception as err:
            print(json.dumps(dict(event='optional_cap_rule_witness_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    if (a.stage=='progress' and a.mode=='cycle'
            and label==f'serial-{a.case}-{a.level}-{run}'):
        try:
            helper=Path(__file__).with_name('amplitude_serial_small_epochs_c813950b.py')
            if digest(helper)!='2d5e1ad16e7cd4cf2a86514bf06ea4d7ec2e3d9788f696e66883ddde59c61cda':
                raise ValueError('serial scalar summary differs from reviewed source')
            from amplitude_serial_small_epochs_c813950b import summarize as serial_summary
            count=serial_summary(a.out,a.case,a.level,run,label,a.mode)
            print(json.dumps(dict(event='serial_native_scalar_summary',
                                  accepted_steps=count)),flush=True)
        except Exception as err:
            print(json.dumps(dict(event='serial_native_scalar_summary_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    if (a.stage in ('progress','finish') and run=='46933018738'
            and source=='a5632ad25713a7e468e27670ed8d2e791af59671' and a.mode=='fold'
            and label=='fold-H150-a30-P-F24-L12x16'):
        try:
            helper=Path(__file__).with_name('amplitude_oneoff_curve_snapshot_c813950b.py')
            if digest(helper)!='dbc36b5f54a956048bda123d470df1943b170204ce4929a41cc4f198c8cef723':
                raise ValueError('frozen curve packet helper differs from reviewed source')
            from amplitude_oneoff_curve_snapshot_c813950b import maybe_run as curve_snapshot
            curve_snapshot(a)
        except Exception as err:
            print(json.dumps(dict(event='optional_curve_snapshot_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    plot_publication=None
    dest=task/'results'/'amplitude_c813950b'/'runs'/run/label
    dest.mkdir(parents=True,exist_ok=True)
    hashes={};expected_states={};copied=[]
    if a.stage!='start':
        for f in sorted(a.out.glob('*')):
            if not f.is_file() or f.suffix not in ('.json','.csv') or f.stat().st_size>=1000000:
                continue
            raw=f.read_bytes()
            if f.suffix=='.json':
                try:
                    data=json.loads(raw)
                except (ValueError,UnicodeDecodeError):
                    continue  # A concurrent incomplete progress write is not a receipt.
                for row in data.get('records',[]) if isinstance(data,dict) else []:
                    state=row.get('state',{})
                    if 'file' in state and 'sha256' in state:
                        expected_states[state['file']]=state['sha256']
            hashes[f.name]=hashlib.sha256(raw).hexdigest()
            (dest/f.name).write_bytes(raw);copied.append(f.name)
        for name,expected in expected_states.items():
            f=a.states/name
            if f.is_file():
                actual=digest(f)
                if actual!=expected:
                    raise ValueError('state hash mismatch: '+name)
                hashes['states/'+name]=actual
    if (a.stage!='start' and run=='46933018738'
            and source=='a5632ad25713a7e468e27670ed8d2e791af59671'
            and label=='fold-H150-a30-P-F24-L12x16'):
        packet=a.out/'curve_snapshot_2150_c813950b_manifest.json'
        if packet.is_file():
            try:
                meta=json.loads(packet.read_bytes())
                pngs={'curve_snapshot_2150_c813950b_fixed_amplitude_energy_profiles.png',
                      'curve_snapshot_2150_c813950b_native_orientation_response.png'}
                names=pngs|{
                    'curve_snapshot_2150_c813950b_fixed_profile_points.csv',
                    'curve_snapshot_2150_c813950b_fixed_spatial_comparisons.csv',
                    'curve_snapshot_2150_c813950b_serial_angle_points.csv',
                    'curve_snapshot_2150_c813950b_figure_sources.json'}
                if meta.get('status')!='completed':
                    plot_publication=dict(status='not_completed',local_status=meta.get('status'))
                else:
                    if (meta.get('run_id')!=run or meta.get('host_source')!=source or
                            meta.get('host_label')!=label or meta.get('plot_source')!='89a4b944f890942d66738a4abcf43741c8813217' or
                            meta.get('request_sha256')!='4d432e084c1142ae0eb664ee280b59f00c3218f3294d3a984eb9795bb691f516' or
                            meta.get('launcher_sha256')!='dbc36b5f54a956048bda123d470df1943b170204ce4929a41cc4f198c8cef723' or
                            meta.get('field_arrays_read')!=0 or meta.get('new_equilibrium_solves')!=0 or
                            set(meta.get('published_files',{}))!=names):
                        raise ValueError('curve packet provenance differs')
                    for name in sorted(names):
                        path=a.out/name;expected=meta['published_files'][name]
                        if (not path.is_file() or path.stat().st_size!=expected['bytes'] or
                                path.stat().st_size>=5_000_000 or digest(path)!=expected['sha256']):
                            raise ValueError('curve packet output differs')
                        if name in pngs:
                            with path.open('rb') as f:
                                if f.read(8)!=bytes.fromhex('89504e470d0a1a0a'):
                                    raise ValueError('invalid PNG signature')
                            shutil.copyfile(path,dest/name)
                            hashes[name]=expected['sha256'];copied.append(name)
                    plot_publication=dict(status='verified_packet_staged_for_git',png_count=2,
                        plot_source=meta['plot_source'],manifest_sha256=digest(packet))
            except Exception as err:
                plot_publication=dict(status='not_completed',error_type=type(err).__name__)
                print(json.dumps(dict(event='curve_snapshot_publication_not_completed',
                                      error_type=type(err).__name__)),flush=True)
    serial_segment_publication=None
    if a.stage=='finish' and a.mode=='cycle' and label==f'serial-{a.case}-{a.level}-{run}':
        try:
            serial_segment_publication,additional=stage_sealed_cycle(
                a.out,a.states,dest,a.case,a.level,run,source,label)
            hashes.update(additional);copied.extend(additional)
        except Exception as err:
            serial_segment_publication=dict(status='not_completed',error_type=type(err).__name__)
            print(json.dumps(dict(event='sealed_native_segment_publication_not_completed',
                                  error_type=type(err).__name__)),flush=True)
    before=command('git','rev-parse','HEAD:README.md').stdout.strip()
    rec=dict(run_id=run,source_commit=source,label=label,stage=a.stage,
             at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             status='running' if a.stage!='finish' else
                    'read each numerical receipt; no automatic acceptance',
             root_readme_blob=before,hashes=hashes,copied_small_files=copied)
    if backup is not None:
        rec['coefficient_log_backup']=backup
    if plot_publication is not None:
        rec['curve_snapshot_publication']=plot_publication
    if serial_segment_publication is not None:
        rec['serial_sealed_segment']=serial_segment_publication
    (dest/'run.json').write_text(json.dumps(rec,indent=2)+'\n')
    status=task/'results'/'amplitude_c813950b'/'status'/(label+'.json')
    status.parent.mkdir(parents=True,exist_ok=True)
    status.write_text(json.dumps(rec,indent=2)+'\n')
    command('git','config','user.name','q151 amplitude Actions c813950b')
    command('git','config','user.email','q151-mechanics@users.noreply.github.com')
    command('git','add',str(dest),str(status))
    if command('git','diff','--cached','--quiet',check=False).returncode:
        print(command('git','commit','-m',
            f'q151 amplitude {label} {a.stage} run {run}').stdout,flush=True)
    attempt=0
    while True:
        attempt+=1
        pull=command('git','pull','--rebase','--no-stat','origin','main',check=False)
        print(pull.stdout,flush=True)
        if pull.returncode:
            conflicts=command('git','diff','--name-only','--diff-filter=U').stdout.splitlines()
            # The current-run receipt can supersede its own earlier heartbeat.
            owned={str(status.relative_to(Path.cwd()))}
            owned.update(str(f.relative_to(Path.cwd())) for f in dest.rglob('*') if f.is_file())
            if conflicts and set(conflicts)<=owned:
                command('git','checkout','--theirs','--',*conflicts)
                command('git','add','--',*conflicts)
                env=dict(os.environ,GIT_EDITOR='true')
                resumed=command('git','rebase','--continue',check=False,env=env)
                print(resumed.stdout,flush=True)
                if resumed.returncode:
                    raise RuntimeError('owned receipt rebase remains unresolved')
            elif conflicts:
                raise RuntimeError('unowned rebase conflict: '+repr(conflicts))
            else:
                time.sleep(min(30,2*attempt));continue
        after=command('git','rev-parse','HEAD:README.md').stdout.strip()
        if after!=before:
            diff=command('git','diff',before,after).stdout
            (dest/'root_rules_changed.diff').write_text(diff)
            rec.update(root_readme_blob=after,root_rules_changed=True,
                       previous_root_readme_blob=before)
            for f in (dest/'run.json',status):
                f.write_text(json.dumps(rec,indent=2)+'\n')
            command('git','add',str(dest),str(status))
            command('git','commit','-m',f'q151 root rule change requires review run {run}')
            print('ROOT RULE CHANGE; REVIEW BEFORE CONTINUING:\n'+diff,flush=True)
        push=command('git','push','origin','HEAD:main',check=False)
        print(push.stdout,flush=True)
        if push.returncode==0:
            if after!=before:
                raise SystemExit(75)
            break
        time.sleep(min(30,2*attempt))

if __name__=='__main__':
    main()
