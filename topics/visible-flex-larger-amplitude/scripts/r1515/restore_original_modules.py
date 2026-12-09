import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent
if len(sys.argv)!=2:raise SystemExit('Usage: restore_original_modules.py OUTPUT_DIRECTORY')
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
def identity(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
packages=[(here/'forced-point-original.json',23544,'3d7b141a47f00d95d9b2fec09137a83155094248'),(here.parent/'r1512'/'explicit-spindle-source.json',6458,'f7fcbc90ec9566ace0ea332e3f8f4e9ecd184567')]
files={};checks={}
for path,size,sha in packages:
 raw=path.read_bytes();ident=identity(raw);assert ident['bytes']==size and ident['git_blob_sha']==sha,(str(path),ident);checks[path.name]=ident
 for name,body in json.loads(raw)['files'].items():
  assert pathlib.PurePosixPath(name).name==name and name not in files
  assert isinstance(body,str) and len(body.encode())<100000
  files[name]=body
for name,body in files.items():(out/name).write_bytes(body.encode())
(out/'source-assembly-identities.json').write_text(json.dumps({'packages':checks,'literal_sources':{name:identity(body.encode()) for name,body in files.items()},'scientific_executions':0},indent=2)+'\n')
print(json.dumps({'verified_packages':len(packages),'literal_files':len(files),'scientific_executions':0}))
