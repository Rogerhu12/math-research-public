import ast,hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent
if len(sys.argv)!=2:raise SystemExit('Usage: restore_original_modules.py OUTPUT_DIRECTORY')
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
def identity(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
specs=[('gauss-distribution-original.json',16979,'b3c6d762c75a1dfe7d16c80b99951f2462dd2e94',('gauss_boundary_projection.py','positive_gauss_projection_budget.py')),('two-clock-parent-original.json',10503,'a723b1d3c116a18e00b41b76ec37d13a97c91d2c',('frenet_staggered_pocket.py','frenet_negative_pocket.py')),('nonradial-parent-original.json',14033,'f1ae7c01a1444e641de6342ad95a4e0019af645d',('frenet_cap_input.py','frenet_common_torsion.py'))]
files={};checks={}
for name,size,sha,wanted in specs:
 raw=(here/name).read_bytes();ident=identity(raw);assert ident['bytes']==size and ident['git_blob_sha']==sha,(name,ident);checks[name]=ident
 doc=json.loads(raw)
 for key in wanted:
  body=doc['files'][key];assert isinstance(body,str) and key not in files
  files[key]=body
for name,body in files.items():
 tree=ast.parse(body,filename=name)
 for node in ast.walk(tree):
  if isinstance(node,ast.ImportFrom) and node.module and node.module.startswith('frenet_'):assert node.module+'.py' in files,(name,node.module)
  if isinstance(node,ast.Import):
   for alias in node.names:
    if alias.name.startswith('frenet_'):assert alias.name+'.py' in files,(name,alias.name)
 (out/name).write_bytes(body.encode())
(out/'source-assembly-identities.json').write_text(json.dumps({'packages':checks,'literal_sources':{name:identity(body.encode()) for name,body in files.items()},'scientific_executions':0},indent=2)+'\n')
print(json.dumps({'verified_packages':len(specs),'literal_files':len(files),'syntax_and_local_imports_checked':True,'scientific_executions':0}))
