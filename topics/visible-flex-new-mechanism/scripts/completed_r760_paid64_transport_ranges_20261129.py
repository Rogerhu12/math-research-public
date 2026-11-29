"""Administrative transport for the three immutable R760-paid64 source ZIPs.

Each successful matrix unit publishes the exact contiguous source bytes. Incomplete
units publish the fully received pages and their ledger for the next attempt.
"""
import argparse
import hashlib
import http.client
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

from completed_artifact_prefetch_20261128 import REPO, digest, emit, plain, require, space, utc, verified_metadata
from completed_r760_paid64_endpoint_prefetch_20261129 import PINNED
from r754_ranged_zip import NoRedirect, api, signed_url

SPAN = 2 * 2**30
PAGE = 16 * 2**20
PIN = 'R760-paid64'
DONORS = ((15277979068,57530937,'4b6e60590fcd6612cbcf05ab95f27df2f839a803392aec258b574209847370fc'),
          (15276188258,7114742915,'49762b330eaf3dc254caf9002b50ab1b730b85ba0aea7c324f37911b8001c38e'))
RETRY = (urllib.error.URLError, TimeoutError, OSError, http.client.IncompleteRead, http.client.RemoteDisconnected)
TRANSIENT = {401,403,408,429,500,502,503,504}
SOFT_DEADLINE = time.monotonic()+55*60

def atomic(path, value):
    part = path.with_suffix('.tmp')
    with part.open('w', encoding='utf-8') as f:
        f.write(plain(value) + '\n')
        f.flush()
        os.fsync(f.fileno())
    part.replace(path)

def items(path):
    spec = json.loads(Path(path).read_bytes())
    require(spec['endpoint']==PIN and len(spec['external_donors'])==2,'unexpected endpoint or donor count')
    sources = [spec]+[json.loads(Path(x['metadata']).read_bytes()) for x in spec['external_donors']]
    rows = []
    for k,(s,pin) in enumerate(zip(sources,(PINNED[PIN],*DONORS))):
        require((s['artifact_id'],s['artifact_bytes'],s['artifact_sha256'])==pin,'original archive pin differs')
        for begin in range(0,s['artifact_bytes'],SPAN):
            rows.append((k,s,begin,min(begin+SPAN,s['artifact_bytes'])))
    require(len(rows)==36,'source range count differs')
    return spec,sources,rows

def paths(folder,index):
    base=Path(folder)/('piece-%02d'%index)
    return base.with_suffix('.bin'),base.with_suffix('.json')

def identity(index,src,lo,hi):
    return dict(part=index,original_id=src['artifact_id'],original_total=src['artifact_bytes'],
                original_sha256=src['artifact_sha256'],lo=lo,end_exclusive=hi,page_size=PAGE)

def retry(label,fn):
    for i in range(8):
        if time.monotonic()>=SOFT_DEADLINE:raise OSError(label+' reached transport soft clock')
        try:return fn()
        except urllib.error.HTTPError as e:
            status=e.code;e.close()
            if status not in TRANSIENT:raise ValueError(label+' HTTP '+str(status)) from None
            category='HTTP '+str(status)
        except RETRY as e:
            category=type(e).__name__
        print('R760_TRANSPORT_RETRY '+plain(dict(operation=label,attempt=i+1,category=category)),flush=True)
        if i<7:time.sleep(min(2**i,30))
    raise OSError(label+' exhausted eight attempts ('+category+')') from None

def validate(data,meta,pin,etag,complete=False):
    doc=json.loads(meta.read_bytes())
    require(doc['source']==pin and doc['scientific_evaluations']==0,'wrong byte range receipt')
    require(re.fullmatch(r'"[^"]+"', doc['strong_etag'] or '') and etag in (None,doc['strong_etag']),
            'different or weak ETag in saved range')
    n=0; hasher=hashlib.sha256(); wanted=pin['end_exclusive']-pin['lo']
    with data.open('rb') as f:
        for stamp in doc['page_sha256']:
            count=min(PAGE,wanted-n)
            require(count>0,'too many saved pages')
            value=f.read(count)
            require(len(value)==count and digest(value)==stamp,'saved byte page digest differs')
            hasher.update(value);n+=count
    require(n==doc['committed_bytes'] and n<=data.stat().st_size and doc['committed_sha256']==hasher.hexdigest(),
            'incomplete range prefix receipt')
    if complete:require(n==wanted==data.stat().st_size and doc['complete'],'range incomplete')
    return doc,hasher,n

def pull_page(src,lo,hi,state):
    if state['url'] is None or time.monotonic()-state['opened']>=180:
        state['url']=signed_url(src['artifact_id'])
        state['opened']=time.monotonic();state['urls']+=1
    try:
        headers={'Range':f'bytes={lo}-{hi}','Accept-Encoding':'identity'}
        if state['tag']:headers['If-Match']=state['tag']
        req=urllib.request.Request(state['url'],headers=headers)
        with urllib.request.build_opener(NoRedirect).open(req,timeout=70) as r:
            tag=r.headers.get('ETag','')
            require(r.status==206 and r.headers.get('Content-Range')==f"bytes {lo}-{hi}/{src['artifact_bytes']}"
                    and r.headers.get('Content-Encoding','identity')=='identity' and re.fullmatch(r'"[^"]+"',tag)
                    and state['tag'] in (None,tag),'range status, original length, strong ETag or encoding differs')
            raw=r.read(hi-lo+2)
            if len(raw)!=hi-lo+1:raise EOFError('short original range')
            state['tag']=tag;return raw
    except EOFError:
        state['url']=None;raise OSError('short original range') from None
    except RETRY:
        state['url']=None;raise

def name(index):
    return 'r76064-full-'+os.environ['GITHUB_RUN_ID']+'-'+str(index)

def existing(index):
    if os.environ.get('GITHUB_RUN_ATTEMPT','1')=='1':return False
    def read():
        with api('/actions/runs/'+os.environ['GITHUB_RUN_ID']+'/artifacts?name='+name(index)+'&per_page=100') as f:
            return json.load(f)
    for x in retry('check existing matrix transport artifact',read)['artifacts']:
        if x['name']==name(index) and not x['expired'] and x['size_in_bytes']>0:
            return True
    return False

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--metadata',required=True);ap.add_argument('--index',required=True,type=int)
    a=ap.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ['GITHUB_REPOSITORY'].lower()==REPO.lower()
            and os.environ['GITHUB_RUN_ID'].isdigit(),'public Actions transport required')
    _,_,rows=items(a.metadata)
    require(0<=a.index<len(rows),'unexpected matrix range')
    if existing(a.index):
        with open(os.environ['GITHUB_OUTPUT'],'a') as f:print('already=true',file=f)
        emit(dict(reused_complete_matrix_artifact=name(a.index),scientific_evaluations=0));return
    _,s,lo,hi=rows[a.index];pin=identity(a.index,s,lo,hi)
    pd=Path('range-current');pd.mkdir(exist_ok=False);data,meta=paths(pd,a.index)
    provider=retry('verify naturally completed original run job and archive',lambda:verified_metadata(s))
    tag=s.get('strong_etag');n=0;h=hashlib.sha256()
    doc=dict(source=pin,provider=provider,scientific_evaluations=0,page_sha256=[],strong_etag=tag,
             committed_bytes=0,committed_sha256=h.hexdigest(),complete=False)
    candidates=[]
    for p in Path('range-previous').glob('*/'+meta.name):
        dm=json.loads(p.read_bytes())
        if dm.get('source')==pin and dm.get('committed_bytes',0)>0:candidates.append((dm['committed_bytes'],p))
    if candidates:
        _,p=max(candidates,key=lambda z:z[0]);d=p.with_suffix('.bin')
        doc,h,n=validate(d,p,pin,tag)
        d.replace(data)
        with data.open('rb+') as f:f.truncate(n)
        tag=doc['strong_etag'];atomic(meta,doc)
    else:data.touch(exist_ok=False)
    disk=space(pd,hi-lo-n);t=time.monotonic()
    state=dict(url=None,opened=0.,urls=0,tag=tag);inherited=n
    with data.open('ab') as f:
        while n<hi-lo:
            start=lo+n;end=min(hi,start+PAGE)-1
            raw=retry('secret-free signed range '+str(s['artifact_id'])+' '+str(start),lambda:pull_page(s,start,end,state))
            f.write(raw);f.flush();os.fsync(f.fileno());h.update(raw);n+=len(raw)
            doc['page_sha256'].append(digest(raw))
            doc.update(strong_etag=state['tag'],committed_bytes=n,committed_sha256=h.hexdigest(),
                       complete=lo+n==hi,last_attempt=os.environ['GITHUB_RUN_ATTEMPT'])
            atomic(meta,doc)
    emit(dict(range=pin,inherited_bytes=inherited,new_original_bytes=n-inherited,finished_sha256=h.hexdigest(),
              signed_url_acquisitions=state['urls'],measured_capacity=disk,administrative_seconds=time.monotonic()-t,
              scientific_evaluations=0))

if __name__=='__main__':
    try:main()
    except Exception as exc:
        emit(dict(transport_complete=False,scientific_evaluations=0,error_type=type(exc).__name__,
                  safe_reason=str(exc) if type(exc) in (ValueError,OSError) else 'range transport interrupted'))
        raise SystemExit(2) from None
