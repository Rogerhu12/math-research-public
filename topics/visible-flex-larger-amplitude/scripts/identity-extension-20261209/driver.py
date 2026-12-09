import base64,datetime,hashlib,json,os,pathlib,posixpath,re,subprocess,time,urllib.request
root=pathlib.Path(os.environ['LARGER_ADMIN_WORK']);root.mkdir(parents=True,exist_ok=True)
repo=root/'repo';base='topics/visible-flex-larger-amplitude/'
apiroot='https://api.github.com/repos/Rogerhu12/math-research-public/'
token=os.environ['GH_TOKEN']
def api(part,data=None):
 payload=None if data is None else json.dumps(data).encode()
 req=urllib.request.Request(apiroot+part,data=payload,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','Content-Type':'application/json'})
 for n in range(10):
  try:
   with urllib.request.urlopen(req,timeout=50) as r:return json.load(r)
  except Exception:
   if n==9:raise
   time.sleep(min(20,2+n))
def identity(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def blob(sha):
 o=api('git/blobs/'+sha);b=base64.b64decode(o['content']);assert len(b)<100000 and identity(b)['git_blob_sha']==sha;return b
def write(path,b):
 path=pathlib.Path(path);path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b if isinstance(b,bytes) else b.encode())
def git(*args,check=True):
 p=subprocess.run(['git',*args],cwd=repo,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 if check and p.returncode:print(p.stderr.decode(),flush=True);raise RuntimeError('git '+args[0]+' failed')
 return p
def val(*a):return git(*a).stdout.decode().strip()
def source(name):
 assert int(val('cat-file','-s','HEAD:'+name))<100000,name
 return git('show','HEAD:'+name).stdout
spec=json.loads(blob(os.environ['LARGER_ADMIN_RECIPE']))
assert spec['format']=='larger-administrative-identity-prepare-v2'
subprocess.run(['git','clone','--quiet','--filter=blob:none','--sparse','--single-branch','--depth=1','--branch','main','https://github.com/Rogerhu12/math-research-public.git',str(repo)],check=True)
git('config','gc.auto','0')
git('fetch','--quiet','--depth=1','origin',spec['baseline'],*spec['historical_commits'])
while True:
 pull=git('pull','--rebase','origin','main',check=False)
 head=val('rev-parse','origin/main');utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
 diff=git('diff',spec['baseline'],'origin/main','--',*spec['rules']).stdout
 if diff:print(diff.decode(),flush=True)
 for name,sha in spec['rules'].items():assert val('rev-parse','origin/main:'+name)==sha,('RULE_CHANGED',name)
 print('ACTUAL_READ_HEAD',head,'UTC',utc,'PULL_RETURN',pull.returncode,flush=True)
 if not pull.returncode:break
 time.sleep(5)
pulls=[{'head':head,'utc':utc,'three_diffs_empty':not bool(diff),'returncode':pull.returncode}]
tree=api('git/trees/'+val('rev-parse','HEAD:'+base.rstrip('/'))+'?recursive=1');assert not tree.get('truncated')
sizes={e['path']:e['size'] for e in tree['tree'] if e['type']=='blob'}
before=sum(sizes.values())
ctree=api('git/trees/'+val('rev-parse','HEAD:'+base+'computations')+'?recursive=1');assert not ctree.get('truncated')
candidates=[e for e in ctree['tree'] if e['type']=='blob' and e['path'].endswith('.json') and 5000<=e.get('size',0)<100000 and any(w in e['path'].lower() for w in ['provenance','registry','binding','delivery','ready','lock','retention'])]
write(root/'metadata-candidates.json',json.dumps(candidates))
old_raw=blob('726f4649168ea2cf02c4b76ca0f5b87cce190e11');write(root/'r1509-original-payload.json',old_raw);old=json.loads(old_raw)
previous=json.loads(source(base+'notes/2026-12-09-native-complete-file-identity-recovery.json'))
def full(p):return p if p.startswith('topics/') else base+p
old['restore_inline']=list(dict.fromkeys([full(p) for p in old['restore_inline']]+[full(e['path']) for e in previous['files']]))
write(root/'verification-input.json',json.dumps(old))
paths={base+'computations/'+e['path'] for e in candidates}
paths.update(old['restore_inline']);paths.update(full(e['path']) for e in old['restore_ended']);paths.update(spec['rules'])
git('sparse-checkout','set','--no-cone',*['/'+p for p in sorted(paths)])
seen=set()
def reader_closure(name):
 assert name.startswith(base+'scripts/') and '..' not in name.split('/')
 if name in seen:return
 seen.add(name);data=source(name);write(root/'old-readers'/name,data);write(repo/name,data)
 for m in re.finditer(rb"from ['\"](\./[^'\"]+)['\"]",data):
  reader_closure(posixpath.normpath(posixpath.join(posixpath.dirname(name),m[1].decode())))
readers={base+'scripts/restore_inline_review_identity_columns.mjs'}
for e in old['restore_ended']:
 for s in e['stages']:readers.add(full(s['reader']))
for name in readers:reader_closure(name)
for name in old['restore_inline']:write(root/'before-current'/name,source(name))
for dest,name in [('inline-reader.mjs','restore_inline_review_identity_columns.mjs'),('whole-reader.mjs','restore_reviewed_whole_file_projections.mjs'),('whole-records.mjs','reviewed_whole_file_reference_records.mjs')]:write(root/dest,source(base+'scripts/'+name))
write(root/'pack.mjs',blob(spec['pack_blob']));write(root/'verify.mjs',blob(spec['verify_blob']))
subprocess.run(['node',str(root/'pack.mjs')],check=True)
manifest=json.loads((root/'whole-identity-manifest.json').read_text());assert manifest['files'] and manifest['old_indices_and_values_preserved']
for name in seen:write(root/'new-readers'/name,(repo/name).read_bytes())
for name in manifest['changes']:
 if name.startswith('scripts/'):write(root/'new-readers'/base/name,(repo/base/name).read_bytes())
for folder in ['old-readers','new-readers']:
 file=root/folder/base/'scripts/restore_inline_review_identity_columns.mjs';write(file,file.read_bytes()+b'\nexport {reviewIdentityText};\n')
subprocess.run(['node',str(root/'verify.mjs')],cwd=repo,check=True)
validation=json.loads((root/'restoration-result.json').read_text());assert validation['all_passed']
for e in manifest['files']:e.pop('original_local',None)
manifest.update({'validation':validation,'native_run':os.environ['GITHUB_RUN_ID'],'actual_pulls':pulls,'input_commit':head,'rules':spec['rules'],'scientific_executions':0,'scope':'Only complete-file identity metadata is shared. Every numerical parameter, scientific string, command, role, return and failure remains literal and restores exact original bytes. No scientific producer was executed.'})
changes=list(dict.fromkeys(manifest['changes']))
after_core=before+sum((repo/base/p).stat().st_size-sizes.get(p,0) for p in changes)
manifest['topic_before']=before;manifest['topic_after_metadata_before_manifest']=after_core
manifest_path='notes/2026-12-09-second-native-identity-extension.json'
assert manifest_path not in sizes
write(repo/base/manifest_path,json.dumps(manifest,ensure_ascii=False,indent=2)+'\n');changes.append(manifest_path)
after=after_core+(repo/base/manifest_path).stat().st_size
assert before-after>100000,('insufficient net administrative saving',before,after)
files=[]
for name in changes:
 body=(repo/base/name).read_bytes();ident=identity(body);assert len(body)<100000,(name,len(body))
 old_sha=val('rev-parse','HEAD:'+base+name) if git('cat-file','-e','HEAD:'+base+name,check=False).returncode==0 else None
 made=api('git/blobs',{'content':body.decode(),'encoding':'utf-8'});assert made['sha']==ident['git_blob_sha']
 files.append({'path':base+name,'sha':old_sha,'content_blob':made['sha'],'content_bytes':len(body)})
result={'format':'larger-administrative-prepared-files-v2','input_commit':head,'actual_pulls':pulls,'files':files,'restore_inline':[base+e['path'] for e in manifest['files']],'manifest_path':base+manifest_path,'validation':validation,'old_rows':manifest['original_count'],'new_rows':manifest['new_count'],'topic_before':before,'topic_after_metadata':after,'net_recovered':before-after,'scientific_executions':0}
text=json.dumps(result,ensure_ascii=False,indent=2)+'\n';assert len(text.encode())<100000
write(root/'prepared-files.json',text)
made=api('git/blobs',{'content':text,'encoding':'utf-8'});assert made['sha']==identity(text.encode())['git_blob_sha']
print('ADMIN_PREPARED_BLOB',made['sha'],'NET_RECOVERED',before-after,'FILES',len(files),'VALIDATION',json.dumps(validation),flush=True)
