"""Verify completed source archives and preserve all native scientific fees before a new model read."""
import argparse,hashlib,json,os,shutil,time,zipfile
from pathlib import Path
from urllib.request import Request,urlopen,HTTPRedirectHandler,build_opener
from urllib.parse import urlsplit

class NoTokenRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        new=super().redirect_request(req,fp,code,msg,headers,newurl)
        if new is not None and urlsplit(newurl).netloc!=urlsplit(req.full_url).netloc:
            new.remove_header('Authorization')
        return new


def sha_file(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(4<<20),b''):h.update(chunk)
    return h.hexdigest()


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--request',type=Path,required=True)
    request=json.loads(parser.parse_args().request.read_bytes())
    root=Path('r890-paid-state')/'originals';root.mkdir(exist_ok=True,parents=True)
    token=os.environ['GH_TOKEN'];repo=request['repository']
    for row in request['scope']['originals']:
        tag=row['kind'];z=root/(tag+'.zip');start=time.monotonic_ns()
        if not z.exists() or z.stat().st_size!=row['size'] or sha_file(z)!=row['sha256']:
            tmp=z.with_suffix('.partial')
            opener=build_opener(NoTokenRedirect())
            for attempt in range(4):
                try:
                    addr=f"https://api.github.com/repos/{repo}/actions/artifacts/{row['artifact']}/zip"
                    req=Request(addr,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json',
                                              'User-Agent':'r890-original-scientific-state'})
                    with opener.open(req,timeout=120) as source,tmp.open('wb') as dst:
                        shutil.copyfileobj(source,dst,4<<20)
                    if tmp.stat().st_size!=row['size'] or sha_file(tmp)!=row['sha256']:
                        raise ValueError('completed original archive byte identity differs')
                    tmp.replace(z);break
                except (OSError,ValueError):
                    if attempt==3:raise
                    time.sleep(2**attempt)
        with zipfile.ZipFile(z) as archive:
            members=archive.infolist();names=[m.filename for m in members]
            if len(set(names))!=len(names):raise ValueError('duplicate original member')
            key=lambda end:next(n for n in names if '/'+n.strip('/').split('/')[-1]=='/'+end)
            fkey=key('final.json');ckey=key('checkpoint.json');fees=key('cost.jsonl')
            fdata=archive.read(fkey);full=json.loads(fdata);checkpoint=json.loads(archive.read(ckey))
            ledger=archive.read(fees);lines=[json.loads(l) for l in ledger.splitlines()]
            if full['identity']!=row['identity'] or full['new_units']!=row['new_units'] or full['exclusive_scientific_ns']!=row['exclusive_ns']:
                raise ValueError('different actual parent run')
            if len(lines)!=row['new_units'] or sum(v[2] for v in lines)!=row['exclusive_ns']:
                raise ValueError('incomplete cumulative scientific ledger')
            if checkpoint['q']!=full['current']['q']:raise ValueError('parent field changed')
            compact=dict(full)
            compact['current']={k:v for k,v in full['current'].items() if k not in ('labs','trials','last_operator')}
            compact['last_operator']={k:v for k,v in full['current']['last_operator'].items() if k!='tags'}
            native=json.dumps(compact,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
            suffix=b'' if tag=='r885' else b'\n'
            if Path(row['native_path']).read_bytes()!=native+suffix:
                raise ValueError('published original native differs from the completed full state')
            idx=[(m.filename,m.file_size,m.CRC) for m in members]
            (root/(tag+'-all-members.json')).write_text(json.dumps(idx,separators=(',',':')))
            receipt=dict(pins=row,member_count=len(idx),final_member=fkey,checkpoint_member=ckey,
                    fees_member=fees,fees_sha256=hashlib.sha256(ledger).hexdigest(),total_fees=len(lines),
                    exclusive_ns=sum(v[2] for v in lines),all_units_kept_in_complete_zip=True,
                    original_io_ns=time.monotonic_ns()-start)
            (root/(tag+'-receipt.json')).write_text(json.dumps(receipt,sort_keys=True))
    print('R890_ORIGINALS '+str([(r['kind'],r['new_units']) for r in request['scope']['originals']]),flush=True)

if __name__=='__main__':main()
