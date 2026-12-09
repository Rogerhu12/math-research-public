import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent
if len(sys.argv)!=2:raise SystemExit('Usage: restore_original_modules.py OUTPUT_DIRECTORY')
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
packages={
 'compact-double-original.json':(42897,'dd2cb3042ec90a6be5776948cfae694ba56d7c2a'),
 'counterphase-original.json':(5907,'799cc5d335d7873015e0b1f052adfef2c1902ecf'),
 'compact-meridian-producer-reconstruction.json':(4811,'d1200c44500f81df6961ded0de4344413eba49d7'),
 'compact-meridian-parent.json':(7536,'091a9b9a6f00536510f91e5fd332a06d333b8553')
}
def identity(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
allfiles={};receipt={}
for name,(size,sha) in packages.items():
 raw=(here/name).read_bytes();ident=identity(raw);assert ident['bytes']==size and ident['git_blob_sha']==sha,(name,ident)
 data=json.loads(raw)
 for key,text in data.get('files',{}).items():
  assert pathlib.PurePosixPath(key).name==key and key not in allfiles
  assert isinstance(text,str) and len(text.encode())<100000
  allfiles[key]=text
 receipt[name]=ident
for name,text in allfiles.items():(out/name).write_bytes(text.encode())
joined='physical_double_smooth_trapezoid_lid.js'
tail='physical_lid_curvature_continuation_tail.js'
(out/'physical_lid_curvature_continuation.js').write_text(allfiles[joined]+'\n'+allfiles[tail])
manifest={'packages':receipt,'modules':{name:identity(text.encode()) for name,text in allfiles.items()},'generated_composite':identity((out/'physical_lid_curvature_continuation.js').read_bytes()),'scope':'Literal extraction and source assembly only. No module is evaluated. The d1200 producer is a cold reconstruction, not the original producer identity.'}
(out/'source-assembly-identities.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'verified_packages':len(packages),'literal_modules':len(allfiles),'composites':1,'scientific_executions':0,'cold_reconstruction_not_original':True}))
