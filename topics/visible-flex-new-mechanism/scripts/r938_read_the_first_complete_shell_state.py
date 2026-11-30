"""Read the small finalized physical state without starting a scientific operation."""
import hashlib
from fractions import Fraction
import io
import json
import os
import urllib.request
from urllib.parse import urlsplit
import zipfile

class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        result=super().redirect_request(req,fp,code,msg,headers,newurl)
        if urlsplit(req.full_url).netloc!=urlsplit(newurl).netloc:
            result.remove_header('Authorization')
        return result
opener=urllib.request.build_opener(SafeRedirect())
BASE='https://api.github.com/repos/Rogerhu12/math-research-public'
def read(path):
    req=urllib.request.Request(BASE+path,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],
                               'Accept':'application/vnd.github+json','User-Agent':'r938-registered-state'})
    with opener.open(req,timeout=45) as r:return r.read()
for run,artifact,digest in [(46323499112,15336613509,'63c0e3701a8b4baa847809a0c9c31b3910967ae5d1a87fa16884ac35c1e037be')]:
    r=json.loads(read('/actions/runs/'+str(run)));assert r['status']=='completed'
    info=json.loads(read('/actions/artifacts/'+str(artifact)));assert info['workflow_run']['id']==run and info['digest']=='sha256:'+digest and info['size_in_bytes']<2**20
    raw=read('/actions/artifacts/'+str(artifact)+'/zip');assert hashlib.sha256(raw).hexdigest()==digest
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        print('R938_SMALL_ENTRIES',[(i.filename,i.file_size) for i in z.infolist()])
        state=json.loads(z.read('state.json'))
        for key,value in state.items():
            if key in ('q','current_proposal'):
                print('R938_ORIGINAL_COORDINATES',key,len(value),hashlib.sha256(json.dumps(value,separators=(',',':')).encode()).hexdigest())
            else:print('R938_ACTUAL_STATE',key,json.dumps(value,separators=(',',':')))
        print('R938_EXACT_ORIGINAL_SMALL_STATE',json.dumps(state,separators=(',',':')))

run=46329091066;art=15337147032;digest='30aced3dc3ab81a782a3d88583d73340c10ef314ea5e0d0c5db3a87f026f85d3'
info=json.loads(read('/actions/artifacts/'+str(art)))
assert info['workflow_run']['id']==run and info['size_in_bytes']==22808 and info['digest']=='sha256:'+digest
raw=read('/actions/artifacts/'+str(art)+'/zip')
assert hashlib.sha256(raw).hexdigest()==digest
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    obj=json.loads(z.read('original-root-and-length-budgets.json'))
    for r in obj['attempts']:
        b=r.get('material_budget',{})
        failed={k:v for k,v in b.get('values',{}).items() if Fraction(v[0])<=0}
        print('R938_ACTUAL_THREE_PLANE_ROW',json.dumps(dict(h=r['h'],middle=r['middle_turn_radius'],center=r.get('center'),residual=r.get('cartesian_residual'),root=r.get('verified_root'),error=r.get('error'),strict=b.get('strict'),failed_names=list(failed),first_two_failed_bounds=dict(list(failed.items())[:2])),separators=(',',':')))
