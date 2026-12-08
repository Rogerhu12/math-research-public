"""Fetch the registered input once, respecting the installation quota reset.
Only a native workflow token is used. Signed redirect destinations are fetched
without an Authorization header and are never printed."""
import hashlib,json,os,pathlib,shutil,time,urllib.error,urllib.request,zipfile
from urllib.parse import urlsplit
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,hdrs,newurl):return None
def fetch(item):
    aid,name,size,digest,member=item;repo=os.environ['GITHUB_REPOSITORY']
    auth={'Authorization':'Bearer '+os.environ['GH_NATIVE_TOKEN'],'Accept':'application/vnd.github+json','User-Agent':'registered-torus-input'}
    url='https://api.github.com/repos/'+repo+'/actions/artifacts/'+str(aid)+'/zip'
    local=pathlib.Path('artifact-'+str(aid)+'.zip')
    request=urllib.request.Request(url,headers=auth);opener=urllib.request.build_opener(NoRedirect())
    start=time.monotonic();attempt=0
    while True:
        try:
            with opener.open(request,timeout=90) as response,local.open('wb') as out:shutil.copyfileobj(response,out)
            break
        except urllib.error.HTTPError as err:
            if err.code in (301,302,303,307,308):
                signed=err.headers.get('Location','');err.close()
                if urlsplit(signed).scheme!='https':raise ValueError('invalid HTTPS artifact redirect')
                try:
                    with urllib.request.urlopen(urllib.request.Request(signed,headers={'User-Agent':'registered-torus-input'}),timeout=150) as response,local.open('wb') as out:shutil.copyfileobj(response,out)
                    break
                except (urllib.error.URLError,TimeoutError):wait=30
            else:
                body=err.read(2048).decode('utf-8','replace').lower()
                limited=err.code==429 or err.code==403 and ('rate limit' in body or err.headers.get('X-RateLimit-Remaining')=='0')
                if not limited and err.code not in (500,502,503,504):raise RuntimeError('native artifact HTTP '+str(err.code)+' for '+str(aid)) from None
                ra=err.headers.get('Retry-After','');reset=err.headers.get('X-RateLimit-Reset','')
                wait=max(90,min(600,90*(attempt+1)),int(ra) if ra.isdigit() else 0,
                         max(0,int(reset)-int(time.time())+15) if limited and reset.isdigit() else 0)
                err.close()
        except (urllib.error.URLError,TimeoutError):wait=30
        attempt+=1
        if time.monotonic()-start+wait>8550:raise RuntimeError('native artifact remained unavailable at the staging deadline')
        print('Native input',aid,'waiting',wait,'seconds before retry',attempt,flush=True);time.sleep(wait)
    raw=local.read_bytes()
    if len(raw)!=size or hashlib.sha256(raw).hexdigest()!=digest:raise ValueError('archive differs from registered size or SHA-256 '+str(aid))
    out=pathlib.Path('registered-input');out.mkdir(exist_ok=True)
    with zipfile.ZipFile(local) as z:
        hits=[n for n in z.namelist() if pathlib.PurePosixPath(n).name==member]
        if len(hits)!=1:raise ValueError('expected exactly one registered member '+member)
        with z.open(hits[0]) as src,(out/member).open('wb') as dest:shutil.copyfileobj(src,dest)
    local.unlink()
    print('Verified',aid,size,digest,member,flush=True)
def main():
    for item in json.loads(os.environ['REGISTERED_TORUS_INPUTS']):fetch(item)
if __name__=='__main__':main()
