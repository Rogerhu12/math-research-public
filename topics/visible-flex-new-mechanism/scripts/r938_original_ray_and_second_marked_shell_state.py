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
from pathlib import Path

def verified(run,art,size,sha):
    info=json.loads(read('/actions/artifacts/'+str(art)))
    assert info['workflow_run']['id']==run and info['size_in_bytes']==size and info['digest']=='sha256:'+sha
    data=read('/actions/artifacts/'+str(art)+'/zip')
    assert len(data)==size and hashlib.sha256(data).hexdigest()==sha
    return data

Path('axis-parent.zip').write_bytes(verified(46330288683,15338040388,816074,'f8624f2470a4fab4953c9e4b60b6f06bc745aa72a08f98f59a5afbb27cdb5038'))
raw=verified(46324758525,15337750400,7202,'ce7e3adb3863a782df33c1d6d074746eedff6a85482c370fd44bb05130a9c90e')
dest=Path('refined-darboux');dest.mkdir(exist_ok=True)
with zipfile.ZipFile(io.BytesIO(raw)) as f:
    member=f.read('state.json')
    (dest/'original-four-moment-shell-state.json').write_bytes(member)
    st=json.loads(member)
    print('R938_ORIGINAL_FOUR_MOMENT_STATUS',json.dumps({k:st.get(k) for k in ('whole_accepted','completed','clock_limit','current_full','baseline_full','new_units','new_exclusive_seconds')},separators=(',',':')))
    print('R938_FOUR_MOMENT_UNPAID_KIND',st.get('unpaid',[None])[0])
