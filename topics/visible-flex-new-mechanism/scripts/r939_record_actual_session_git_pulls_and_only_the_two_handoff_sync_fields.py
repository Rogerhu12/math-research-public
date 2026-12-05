import datetime,json,os,re,signal,subprocess,time
from pathlib import Path
TOPIC='topics/visible-flex-new-mechanism'
EXPECTED={'README.md':'b9484a599d60e395cafa7258690df32bca330fc2',TOPIC+'/README.md':'54ea7190110fd3437ef032ea4d51363d401ac264'}
PRIVATE='f91824ac60d4bc6180e9920d249caacfde83f714'
def utc():return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
base=Path(os.environ['RUNNER_TEMP'])/('visible-publish-'+os.environ['GITHUB_RUN_ID']);base.mkdir()
stage=os.environ['STAGED_BRANCH']
if stage != 'main' and not re.fullmatch(r'astra-4fe8b2c7-[a-z0-9-]+',stage):raise ValueError('Unknown authorized staging branch')
env=dict(os.environ)
env.update(GIT_CONFIG_COUNT='5',GIT_CONFIG_KEY_0='credential.helper',GIT_CONFIG_VALUE_0='',GIT_CONFIG_KEY_1='credential.helper',
 GIT_CONFIG_VALUE_1='!f() { printf "%s\\n" "username=x-access-token" "password=$MR_TOKEN"; }; f',
 GIT_CONFIG_KEY_2='gc.auto',GIT_CONFIG_VALUE_2='0',GIT_CONFIG_KEY_3='maintenance.auto',GIT_CONFIG_VALUE_3='false',
 GIT_CONFIG_KEY_4='fetch.writeCommitGraph',GIT_CONFIG_VALUE_4='false',GIT_TERMINAL_PROMPT='0')
def run(cwd,*args,check=True):
 visible=args[0] in ('clone','fetch','pull','push')
 if visible:print('GIT_BEGIN',args[0],utc(),flush=True)
 proc=subprocess.Popen(['git',*args],cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True)
 try:
  out,err=proc.communicate(timeout=120);code=proc.returncode
 except subprocess.TimeoutExpired:
  try:os.killpg(proc.pid,signal.SIGKILL)
  except ProcessLookupError:pass
  out,err=proc.communicate();code=124
  err+='\nNative git command timed out after 120 seconds; the complete child process group was stopped.'
 p=subprocess.CompletedProcess(['git',*args],code,out,err)
 if visible:print('GIT_END',args[0],p.returncode,utc(),flush=True)
 if check and p.returncode:raise RuntimeError('git '+args[0]+' returned '+str(p.returncode)+' '+p.stderr.replace(env.get('MR_TOKEN','unused-secret'),'<redacted>')[-2000:])
 return p
def git(cwd,*args):return run(cwd,*args).stdout.strip()
report={'run_id':os.environ['GITHUB_RUN_ID'],'staged_branch':stage,'started_at':utc(),'scientific_evaluations':0,'rounds':[],'pushed':False}
def checkpoint():
 Path('publication-receipt.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
try:
 if not env.get('MR_TOKEN'):raise RuntimeError('Authorized repository token is unavailable')
 public=base/'public';private=base/'private'
 git(base,'clone','--filter=blob:none','--depth=256','--sparse','--branch',stage,'https://github.com/Rogerhu12/math-research-public.git',str(public))
 report['staged_commit']=git(public,'rev-parse','HEAD')
 git(public,'config','user.name','Astra-new-mechanism-4fe8b2c7-20261202')
 git(public,'config','user.email','math-research-astra@users.noreply.github.com')
 git(public,'fetch','--filter=blob:none','--depth=256','origin','main')
 while run(public,'merge-base','HEAD','FETCH_HEAD',check=False).returncode:
  git(public,'fetch','--filter=blob:none','--deepen=256','origin','main',stage)
 fork=git(public,'merge-base','HEAD','FETCH_HEAD')
 paths=git(public,'diff','--name-only',fork,'HEAD').splitlines()
 if any(not(p.startswith(TOPIC+'/') or p.startswith('.github/workflows/visible-')) for p in paths):raise ValueError('Staged changes exceed this publication task')
 git(public,'sparse-checkout','set','--no-cone','/README.md','/'+TOPIC+'/README.md','/'+TOPIC+'/HANDOFF.md',*('/'+p for p in paths))
 if not paths:
  # The staged final tree equals its common ancestor: all research is already upstream.
  # Keep the remote staging history; only synchronize this disposable clone from fetched main.
  report['content_identical_staging_base']=fork
  git(public,'switch','--detach','FETCH_HEAD')
 # Public synchronization is independent of availability of the private repository.
 if stage=='main':
  first=run(public,'pull','--rebase','--no-autostash','origin','main',check=False)
  first_head=git(public,'rev-parse','FETCH_HEAD');first_local=git(public,'rev-parse','HEAD')
  first_blobs={p:git(public,'rev-parse','HEAD:'+p) for p in EXPECTED}
  report['public_before_private']={'after_actual_pull':first_head,'local_after_rebase':first_local,'public_utc':utc(),'returncode':first.returncode,'public_readme_blobs':first_blobs}
  checkpoint();print('PUBLIC_PULL_BEFORE_PRIVATE '+json.dumps(report['public_before_private'],ensure_ascii=False,separators=(',',':')),flush=True)
  if first_blobs!=EXPECTED:raise ValueError('Public README changed after the independent pull; read its diff')
  if first.returncode and git(public,'diff','--name-only','--diff-filter=U'):
   raise RuntimeError('The clean public synchronization requires a substantive rebase conflict review')
 git(base,'clone','--filter=blob:none','--depth=64','--sparse','--branch','main','https://github.com/Rogerhu12/math-research.git',str(private))
 git(private,'sparse-checkout','set','--no-cone','/README.md','/QUEUE.md')
 report['private_pull_attempts']=[]
 for attempt in range(3):
  private_pull=run(private,'pull','--rebase','--no-autostash','origin','main',check=False)
  phead=git(private,'rev-parse','HEAD');pblob=git(private,'rev-parse','HEAD:README.md');ptime=utc()
  row_private={'private_after_actual_pull':phead,'private_utc':ptime,'private_root_blob':pblob,'returncode':private_pull.returncode}
  report['private_pull_attempts'].append(row_private);checkpoint()
  print('PRIVATE_PULL_ATTEMPT '+json.dumps(row_private,separators=(',',':')),flush=True)
  if pblob!=PRIVATE:raise ValueError('Private root README changed; read its actual private diff before publishing')
  if not private_pull.returncode:
   report['private_pull']={k:v for k,v in row_private.items() if k!='returncode'};break
  report['private_last_stderr']=private_pull.stderr.replace(env.get('MR_TOKEN','unused-secret'),'<redacted>')[-2000:]
  checkpoint()
  if git(private,'diff','--name-only','--diff-filter=U'):raise RuntimeError('The clean private repository has a substantive rebase conflict')
  if attempt<2:time.sleep(5*(attempt+1))
 if private_pull.returncode:raise RuntimeError('Private pull retried after every README check: '+report['private_last_stderr'])
 rows=[l for l in (private/'QUEUE.md').read_text().splitlines() if l.lstrip().startswith('|') and 'visible-flex-new-mechanism' in l]
 if len(rows)!=1 or '进行中' not in rows[0] or 'Astra-new-mechanism-4fe8b2c7-20261202' not in rows[0]:raise ValueError('Queue no longer records this ongoing session')
 own_unpublished_sync_commit=False
 while True:
  before=git(public,'rev-parse','HEAD')
  public_pull=run(public,'pull','--rebase','--no-autostash','origin','main',check=False)
  after=git(public,'rev-parse','FETCH_HEAD');local_after=git(public,'rev-parse','HEAD')
  blobs={p:git(public,'rev-parse','HEAD:'+p) for p in EXPECTED}
  pubtime=utc()
  row={'before':before,'after_actual_pull':after,'local_after_rebase':local_after,'public_utc':pubtime,'public_readme_blobs':blobs,'returncode':public_pull.returncode}
  row.update(report['private_pull']);row['queue_current_session_ongoing']=True
  report['rounds'].append(row);checkpoint()
  print('ACTUAL_PULL_ROUND '+json.dumps(row,ensure_ascii=False,separators=(',',':')),flush=True)
  if blobs!=EXPECTED:raise ValueError('Public README changed; read the actual diff before publishing')
  if public_pull.returncode:
   report['rebase_conflicts']=report.get('rebase_conflicts',[])
   def without_sync_times(s):
    s=re.sub(r'公开最近成功的终端 pull／双 README 检查为 \*\*[^*\n]+\*\*。','PUBLIC_ACTUAL_PULL_RECORD',s)
    return re.sub(r'私库最近实际终端 pull 为 \*\*[^*\n]+\*\*','PRIVATE_ACTUAL_PULL_RECORD',s)
   continuation=public_pull
   while continuation.returncode:
    conflicts=git(public,'diff','--name-only','--diff-filter=U').splitlines()
    if conflicts!=[TOPIC+'/HANDOFF.md']:
     report['unresolved_conflicts']=conflicts;checkpoint()
     raise RuntimeError('Rebase needs a concrete content merge; conflicts='+repr(conflicts)+' '+continuation.stderr.replace(env.get('MR_TOKEN','unused-secret'),'<redacted>')[-1800:])
    path=conflicts[0]
    versions={n:git(public,'show',':'+str(n)+':'+path) for n in (1,2,3)}
    hashes={str(n):git(public,'rev-parse',':'+str(n)+':'+path) for n in (1,2,3)}
    if without_sync_times(versions[1])==without_sync_times(versions[2]):
     chosen=3;why='upstream differs from merge base only in the two actual-pull fields'
    elif without_sync_times(versions[1])==without_sync_times(versions[3]):
     chosen=2;why='replayed commit differs from merge base only in the two actual-pull fields'
    else:
     report['unresolved_handoff_versions']=hashes;checkpoint()
     for n in (1,2,3):print('HANDOFF_REBASE_VERSION '+json.dumps({'stage':n,'git_blob':hashes[str(n)],'content':versions[n]},ensure_ascii=False),flush=True)
     raise RuntimeError('Handoff has substantive edits on both sides; inspect the three saved git blob addresses '+json.dumps(hashes))
    (public/path).write_text(versions[chosen]+'\n');git(public,'add','--',path)
    mode='skip' if run(public,'diff','--cached','--quiet',check=False).returncode==0 else 'continue'
    report['rebase_conflicts'].append({'at':utc(),'path':path,'versions':hashes,'chosen_stage':chosen,'reason':why,'action':mode})
    checkpoint()
    continuation=run(public,'-c','core.editor=true','rebase','--'+mode,check=False)
    current_blobs={p:git(public,'rev-parse','HEAD:'+p) for p in EXPECTED}
    if current_blobs!=EXPECTED:
     report['changed_readmes_after_rebase_resolution']=current_blobs;checkpoint()
     raise ValueError('README changed while continuing the actual rebase; inspect its diff')
   local_after=git(public,'rev-parse','HEAD');pubtime=utc()
   row['after_original_pull_command']=row['after_actual_pull']
   row['local_after_rebase']=local_after;row['public_utc']=pubtime
   row['completed_rebase_after_sync_only_conflict']=True
   checkpoint();print('ACTUAL_REBASE_COMPLETED '+json.dumps(row,ensure_ascii=False,separators=(',',':')),flush=True)
  # FETCH_HEAD is the durable remote main read by this pull; local HEAD can be amended below.
  # A rebase may drop a timestamp-only local commit, so never amend an upstream commit.
  if stage=='main':
   local_count=int(git(public,'rev-list','--count','FETCH_HEAD..HEAD'))
   if local_count not in (0,1):raise RuntimeError('Unexpected unpublished history in disposable main-only synchronization clone')
   own_unpublished_sync_commit=(local_count==1)
  fetched_blobs={p:git(public,'rev-parse','FETCH_HEAD:'+p) for p in EXPECTED}
  row['fetched_remote_readme_blobs']=fetched_blobs
  if fetched_blobs!=EXPECTED:raise ValueError('Public README changed in fetched remote main; inspect its diff')
  h=public/TOPIC/'HANDOFF.md';content=h.read_text()
  content,n=re.subn(r'公开最近成功的终端 pull／双 README 检查为 \*\*[^*\n]+\*\*。',
      '公开最近成功的终端 pull／双 README 检查为 **'+pubtime+' / '+after+'**。',content,count=1)
  if n!=1:raise ValueError('Public pull sentence missing')
  content,n=re.subn(r'私库最近实际终端 pull 为 \*\*[^*\n]+\*\*',
      '私库最近实际终端 pull 为 **'+ptime+' / '+phead+'**',content,count=1)
  if n!=1 or len(content.encode())>=10000:raise ValueError('Handoff private record missing or 10KB limit exceeded')
  h.write_text(content);git(public,'add','--',TOPIC+'/HANDOFF.md')
  if run(public,'diff','--cached','--quiet',check=False).returncode:
   if own_unpublished_sync_commit:git(public,'commit','--amend','--no-edit')
   else:git(public,'commit','-m','Record actual Actions terminal pulls and unchanged rules');own_unpublished_sync_commit=True
  row['queue_current_session_ongoing']=True
  p=run(public,'push','origin','HEAD:main',check=False)
  if p.returncode==0:
   report.update(pushed=True,pushed_commit=git(public,'rev-parse','HEAD'));break
  report['last_push_stderr']=p.stderr.replace(env.get('MR_TOKEN','unused-secret'),'<redacted>')[-2000:];checkpoint()
  print('PUSH_REJECTION '+report['last_push_stderr'],flush=True)
  if any(s in p.stderr.lower() for s in ('non-fast-forward','fetch first','[rejected]','cannot lock ref')):
   print('Concurrent main: immediately actual git pull --rebase, compare both rules, retry.',flush=True);continue
  raise RuntimeError('Authorized git push failed without a non-fast-forward response')
except Exception as exc:
 report['error']=str(exc)
finally:
 report['completed_at']=utc();checkpoint()
 print('ACTUAL_PUBLICATION_FINISHED '+json.dumps(report,ensure_ascii=False,separators=(',',':')),flush=True)
if not report['pushed']:raise SystemExit(1)
