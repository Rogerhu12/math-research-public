"""Bind the precise last accepted state saved before the earlier job's wall-clock limit."""
import hashlib
import io
import json
import os
import sys
import time
import urllib.request
import zipfile
from pathlib import Path
import numpy as np

def main():
    cp,member,out=map(Path,sys.argv[1:]);cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    repo=os.environ['GITHUB_REPOSITORY'];token=os.environ['GH_TOKEN']
    url='https://api.github.com/repos/'+repo+'/actions/artifacts/'+str(cfg['parent_artifact'])
    headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','User-Agent':'real-mathematical-input'}
    meta=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=40))
    expected=cfg['parent_archive_sha256']
    if meta['workflow_run']['id']!=48310752664 or meta['digest']!='sha256:'+expected or meta['size_in_bytes']!=12304:
        raise ValueError('previous actual returned archive mismatch')
    # Follow the signed redirect without forwarding credentials.
    class Redirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers2,newurl):
            return urllib.request.Request(newurl,headers={'User-Agent':'real-mathematical-input'})
    client=urllib.request.build_opener(Redirect())
    for attempt in range(5):
        try:
            blob=client.open(urllib.request.Request(url+'/zip',headers=headers),timeout=60).read()
            if hashlib.sha256(blob).hexdigest()!=expected:raise ValueError('archive SHA mismatch')
            break
        except OSError:
            if attempt==4:raise
            time.sleep(4*2**attempt)
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        data=archive.read(member.name)
    member.parent.mkdir(exist_ok=True);member.write_bytes(data)
    with np.load(io.BytesIO(data)) as raw:
        hist=json.loads(str(raw['history']))
        if len(hist)!=26 or raw['pose'].shape!=(4,) or not np.isclose(hist[-1]['gram'],.4174685808767503,rtol=0,atol=1.e-13):
            raise ValueError('not the actual twenty-sixth accepted step')
        cfg['world_sha']=hashlib.sha256(data).hexdigest()
        print('RETAINED_ENRICHED_WORLD',len(hist),cfg['world_sha'],json.dumps(hist[-1]),flush=True)
    (out/'resolved-actual-input.json').write_text(json.dumps(cfg,sort_keys=True)+'\n')

if __name__=='__main__':
    main()
