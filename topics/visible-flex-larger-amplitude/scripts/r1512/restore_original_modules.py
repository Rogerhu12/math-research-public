import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent
if len(sys.argv)!=2:raise SystemExit('Usage: restore_original_modules.py OUTPUT_DIRECTORY')
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
packages={
 'explicit-spindle-source.json':(6458,'f7fcbc90ec9566ace0ea332e3f8f4e9ecd184567'),
 'explicit-spindle-original.json':(7190,'b55c844bd074fd4e0ce4e8c7e7462aedde3ef0e7'),
 'mirrored-low-rim-original.json':(6630,'4bb1bb534bfb35ce48ee824b60fa8d4d6e72f7eb'),
 'raised-flat-ball-original.json':(5380,'f87c44b182828ab8855c4c92ab8960799cfe0f1e'),
 'different-R1421-side-context.json':(19069,'e0dfe18abef7cc2d11d6eb67836bd0499dc4bde8')
}
def identity(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
kept={};proof={}
for name,(size,sha) in packages.items():
 raw=(here/name).read_bytes();ident=identity(raw);assert ident['bytes']==size and ident['git_blob_sha']==sha,(name,ident);proof[name]=ident
 if name=='different-R1421-side-context.json':continue
 doc=json.loads(raw)
 for key,text in doc.get('files',{}).items():
  assert pathlib.PurePosixPath(key).name==key and key not in kept
  assert isinstance(text,str) and len(text.encode())<100000
  kept[key]=text
 if name=='raised-flat-ball-original.json':kept['raised_flat_opposite_ball_check.js']=doc['source']
for name,text in kept.items():(out/name).write_bytes(text.encode())
(out/'source-assembly-identities.json').write_text(json.dumps({'packages':proof,'literal_sources':{name:identity(text.encode()) for name,text in kept.items()},'scope':'Exact literal extraction only. No mathematical producer executed. The R1421 context is a different donor and its cap estimates are not transferred.'},indent=2)+'\n')
print(json.dumps({'verified_packages':len(packages),'literal_files':len(kept),'scientific_executions':0}))
