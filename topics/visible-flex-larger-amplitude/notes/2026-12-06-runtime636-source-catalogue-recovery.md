# 636-file source catalogue recovery

The completed 13 November source-copy inventory at `notes/2026-11-13-strong-full-tangent-runtime-source-manifest.json.gz` contains names, sizes and hashes. Git stores its original bytes at `8ef38046e8b04adc6da1093c0730e1fc8747c2c9`, blob `69bbcc662598af57ef9578c8fff551b9c23a7deb`. The program below rebuilds it from an independent 669-file inventory and the actual 636 source files. Run it from a Git checkout with the two named historical commits using Python 3 and a fresh output path as its first argument.

```python
from pathlib import Path
import json,gzip,hashlib,subprocess,sys
R='b658b6b7c2d1bf971bef34e6f7afd406d9ce771d'
O='60321451c058c6a51da58c37ae5ec6f2d1145f74'
T='topics/visible-flex-larger-amplitude/'
I='notes/2026-11-13-strong-q098-geometry-private-source-manifest.json'
S=lambda b:hashlib.sha256(b).hexdigest()
def get(rev,path):
 return subprocess.run(['git','show',rev+':'+T+path],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL).stdout
a=get(R,I)
assert S(a)=='610a0572b62a2df81c5bba0114d8d1cb42975fcd029fa10e51ebf13b4f2dab4a'
ex={201,202,203,204,265,267,268,283,298,299,304,305,306,311,313,314,315,316,317,318,327,334,335,336,343,360,362,365,460,462,532,533,554}
rows=[]
for i,v in enumerate(json.loads(a)['files']):
 if i in ex:continue
 n='computations/'+v['file']
 for rev in (R,O):
  b=get(rev,n)
  if len(b)==v['bytes'] and S(b)==v['sha256']:break
 else:raise ValueError(n)
 rows.append(dict(file=n,bytes=len(b),sha256=S(b)))
assert len(rows)==636 and sum(v['bytes'] for v in rows)==6085601
p='/workspace/scratch/d1aa462cfc02/strong-work/'
end='/topics/visible-flex-larger-amplitude'
fresh='strong_full_flow_tangent_storage.mjs strong_full_tangent_tail_worker.mjs strong_full_tangent_tail_client.py strong_full_tangent_resource_guard.py strong_full_tangent_actual_bvp.py strong_full_tangent_accepted_audit.py strong_saved_chart_control_response.py strong_secant_actual_bvp.py strong_secant_actual_bvp_v2.py strong_prefix_amplitude_screen.py'.split()
d=dict(scope='Independent unchanged original computation tree plus fresh full-flow storage wrappers; source files are real copies, not links. Numerical tail MJS originals unchanged. Only notes resolves to the shared original run directory.',created_utc='2026-11-13T08:56:22.759973+00:00',root=p+'full-tangent-runtime'+end,original_root=p+'runtime'+end,fresh_files=fresh,files=sorted(rows,key=lambda x:x['file']))
raw=(json.dumps(d,indent=2)+'\n').encode()
assert len(raw)==117067 and S(raw)=='0027fdb75cc1559f03423cfce5c11ef02428e85cf75ffbe307883c0652a2d51d'
z=bytearray(gzip.compress(raw,compresslevel=9,mtime=0));z[9]=3
assert len(z)==35444 and S(z)=='8cc0236a605861ce7ce23eb3230f8d1f61f1b18c8434f5db91ef1fc18e49bf4a'
Path(sys.argv[1]).write_bytes(z)
```

The source-preparation manifest and its narrative identify this catalogue. The q106 six-control and both q122 frontload plans record its uncompressed SHA. The q098 accepted manifest names the preparation manifest. The 17,788 distinct topic/workflow text blobs at `7233e4193c2be896e50dc4d8f21a931e4d40a045` were checked. These surviving records describe provenance. The downstream workers take the actual sources and state packets. The independent source inventory, all sources, state inputs and accepted outputs retain their separate recovery identities.
