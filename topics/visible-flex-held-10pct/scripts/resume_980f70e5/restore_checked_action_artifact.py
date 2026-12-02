"""Download one Actions archive with a complete digest and ZIP check, then restore safe members."""
import argparse,hashlib,json,os,shutil,time,urllib.request,urllib.error,zipfile
from pathlib import Path,PurePosixPath
REPO='Rogerhu12/math-research-public'
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):return None

def api(path):
    request=urllib.request.Request('https://api.github.com/repos/'+REPO+'/'+path,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(request,timeout=90) as stream:return json.load(stream)

def download(artifact,dest,expected=None):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    info=api('actions/artifacts/'+str(artifact));digest=info.get('digest','').removeprefix('sha256:')
    assert len(digest)==64 and not info['expired']
    if expected is not None:assert digest==expected,(artifact,digest)
    archive=dest.parent/(str(artifact)+'.zip');part=archive.with_suffix('.partial')
    for attempt in range(8):
        try:
            if archive.exists():
                with archive.open('rb') as stream:actual=hashlib.file_digest(stream,'sha256').hexdigest()
            else:actual=None
            if actual!=digest:
                request=urllib.request.Request(info['archive_download_url'],headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json'})
                try:response=urllib.request.build_opener(NoRedirect).open(request,timeout=90)
                except urllib.error.HTTPError as error:
                    if error.code not in (301,302,303,307,308):raise
                    url=error.headers['Location'];assert url.startswith('https://')
                    # The signed storage redirect receives no GitHub authorization header.
                    response=urllib.request.urlopen(url,timeout=120)
                with response,part.open('wb') as target:shutil.copyfileobj(response,target,1<<20)
                with part.open('rb') as stream:actual=hashlib.file_digest(stream,'sha256').hexdigest()
                assert actual==digest,(artifact,actual)
                part.replace(archive)
            with zipfile.ZipFile(archive) as zz:
                assert zz.testzip() is None
                members=zz.infolist();assert members
                for entry in members:
                    name=PurePosixPath(entry.filename)
                    assert not name.is_absolute() and '..' not in name.parts
                    if entry.is_dir():continue
                    path=dest/name;path.parent.mkdir(parents=True,exist_ok=True)
                    with zz.open(entry) as source,path.open('wb') as target:shutil.copyfileobj(source,target,1<<20)
            report={'artifact':artifact,'zip_sha256':digest,'bytes':info['size_in_bytes'],'members':len(members)}
            (dest/'restored-artifact.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True);return report
        except Exception as error:
            print('artifact recovery retry',artifact,attempt,type(error).__name__,flush=True)
            if attempt==7:raise
            time.sleep(min(30,3*2**attempt))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--artifact',type=int,required=True);p.add_argument('--sha');p.add_argument('--out',type=Path,required=True);a=p.parse_args();download(a.artifact,a.out,a.sha)
