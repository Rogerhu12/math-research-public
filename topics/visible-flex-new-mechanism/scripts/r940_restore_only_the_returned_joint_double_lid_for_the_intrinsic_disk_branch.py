"""Bind the physical return of the specified joint run before a new intrinsic solve."""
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
    headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json','User-Agent':'restore-actual-double-physical-return'}
    endpoint='https://api.github.com/repos/'+os.environ['GITHUB_REPOSITORY']+'/actions/runs/'+str(cfg['parent_run'])
    def fetch(url):
        return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=45))
    for _ in range(85):
        state=fetch(endpoint)
        if state['head_sha']!=cfg['parent_head']:raise ValueError('parent trigger')
        if state['status']=='completed':break
        time.sleep(45)
    else:raise TimeoutError('waiting for original double-lid run')
    artifacts=fetch(endpoint+'/artifacts')['artifacts']
    data=[item for item in artifacts if item['name']==cfg['parent_name']]
    if len(data)!=1:raise ValueError('parent returned no unique state artifact')
    item=data[0];digest=item['digest'].split(':',1)[1]
    class Redirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers2,newurl):
            return urllib.request.Request(newurl,headers={'User-Agent':'restore-actual-double-physical-return'})
    client=urllib.request.build_opener(Redirect())
    for i in range(6):
        try:
            blob=client.open(urllib.request.Request(item['archive_download_url'],headers=headers),timeout=75).read()
            if hashlib.sha256(blob).hexdigest()!=digest:raise ValueError('parent archive digest')
            break
        except OSError:
            if i==5:raise
            time.sleep(5*2**i)
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        prior=json.loads(archive.read(cfg.get('parent_configuration','resolved-actual-input.json')))
        if prior.get('world_sha')!=cfg.get('required_parent_input',cfg['initial_103_digest']):raise ValueError('parent bound to another body')
        payload=archive.read(member.name)
    member.parent.mkdir(exist_ok=True);member.write_bytes(payload)
    raw=np.load(io.BytesIO(payload));history=json.loads(str(raw['history']))
    if raw['pose'].shape!=(5,) or 'base_coefficients' not in raw:raise ValueError('returned world representation')
    if 'required_parent_input' in cfg and str(raw['predecessor'])!=cfg['required_parent_input']:
        raise ValueError('mismatched accepted world ancestry')
    cfg['world_sha']=hashlib.sha256(payload).hexdigest()
    cfg['parent_metadata']={'id':item['id'],'archive_sha256':digest,'bytes':item['size_in_bytes'],
                            'genuine_steps':len(history),'original_conclusion':state['conclusion']}
    (out/'resolved-intrinsic-double-input.json').write_text(json.dumps(cfg,sort_keys=True)+'\n')
    print('EXACT_PHYSICAL_PARENT_FOR_THE_INTRINSIC_DISK',cfg['world_sha'],json.dumps(cfg['parent_metadata']),flush=True)
if __name__=='__main__':
    main()
