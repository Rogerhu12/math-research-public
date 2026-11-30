"""Read the small finalized physical state without starting a scientific operation."""
import hashlib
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
from pathlib import Path,PurePosixPath
ART=15338128635;RUN=46330811423
SHA='cce064192909752175844c283c2a1043b1a884225c484077e99f6c7c5d5d9a7c'
m=json.loads(read('/actions/artifacts/'+str(ART)))
if m['workflow_run']['id']!=RUN or m['size_in_bytes']!=706178 or m['digest']!='sha256:'+SHA:raise ValueError('different two-field public artifact')
raw=read('/actions/artifacts/'+str(ART)+'/zip')
if len(raw)!=706178 or hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError('different actual two-field returns')
out=Path('r938-official-two-field-state');out.mkdir(exist_ok=True)
with zipfile.ZipFile(io.BytesIO(raw)) as f:
    for z in f.infolist():
        name=PurePosixPath(z.filename)
        if z.file_size>12*2**20 or name.is_absolute() or '\\' in z.filename or '..' in name.parts:
            raise ValueError('unexpected retained-state member')
        if z.is_dir():continue
        dst=out/name;dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(f.read(z))
    s=json.loads(f.read('state.json'));local=json.loads(f.read('first-bridge-measurements.json'))
    print('R938_PRIOR_TWO_FIELD_FULL',json.dumps({k:s.get(k) for k in ('q_id','whole_accepted','new_units','new_exclusive_seconds','current_full','baseline_full','proposed_full','error')},separators=(',',':')))
    print('R938_PRIOR_TWO_FIELD_BRIDGE',json.dumps([dict(indices=r['indices'],bridge_accepted=r['accepted_first_bridge'],
        work=r.get('work',{}).get('merit'),independent=r.get('independent',{}).get('merit'),trials=len(r.get('trials',[]))) for r in local['history']],separators=(',',':')))
    print('R938_PRIOR_TWO_FIELD_FILES',[(x.filename,x.file_size,x.CRC) for x in f.infolist()])
