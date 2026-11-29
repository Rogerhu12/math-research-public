"""Verify the complete original public R892 job and its complete nested R891 and R890 ledgers and ancestors."""
import argparse,hashlib,json,os,shutil,time,zipfile
from pathlib import Path
from urllib.request import Request,build_opener
from r890_verified_completed_physical_source_archives import NoTokenRedirect,sha_file

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--request',type=Path,required=True)
    opt=json.loads(p.parse_args().request.read_bytes())
    row=opt['scope']['r892_complete'];parents=[opt['scope']['r891_complete']]
    folder=Path('r896-paid-state/originals');folder.mkdir(parents=True,exist_ok=True)
    zpath=folder/'r892.zip';partial=folder/'r892.partial'
    if not zpath.exists() or zpath.stat().st_size!=row['size'] or sha_file(zpath)!=row['sha256']:
        opener=build_opener(NoTokenRedirect());src=f"https://api.github.com/repos/{opt['repository']}/actions/artifacts/{row['artifact']}/zip"
        req=Request(src,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json','User-Agent':'paid-R896'})
        for attempt in range(4):
            try:
                with opener.open(req,timeout=180) as response,partial.open('wb') as dst:
                    shutil.copyfileobj(response,dst,4<<20)
                if partial.stat().st_size!=row['size'] or sha_file(partial)!=row['sha256']:
                    raise ValueError('incomplete parent archive')
                partial.replace(zpath);break
            except (OSError,ValueError):
                if attempt==3:raise
                time.sleep(2**attempt)
    with zipfile.ZipFile(zpath) as archive:
        info=archive.infolist();names=[m.filename for m in info]
        if len(set(names))!=len(names):raise ValueError('duplicate completed original member')
        # Nested predecessor ZIPs are copied byte-for-byte inside the paid parent.
        def one(suffix):
            hits=[n for n in names if n==suffix or n.endswith('/'+suffix)]
            if len(hits)!=1:raise ValueError('parent member not unique '+suffix)
            return hits[0]
        first=one('final.json');ck=one('checkpoint.json');cost=one('cost.jsonl')
        full=json.loads(archive.read(first));state=json.loads(archive.read(ck))
        if state!=full['current'] or full['identity']!=row['identity']:raise ValueError('parent terminal mismatch')
        rows=[json.loads(v) for v in archive.read(cost).splitlines()]
        if len({v[0] for v in rows})!=len(rows):raise ValueError('duplicate parent scientific charges')
        if len(rows)!=row['new_units'] or sum(v[2] for v in rows)!=row['exclusive_ns']:
            raise ValueError('different original scientific ledger')
        if full['new_units']!=row['new_units'] or full['exclusive_scientific_ns']!=row['exclusive_ns']:
            raise ValueError('different full original terminal')
        keep=[]
        for ancestor in parents:
            tag=ancestor['kind'];name=one('originals/'+tag+'.zip')
            receipt=json.loads(archive.read(one('originals/'+tag+'-receipt.json')))
            digest=hashlib.sha256();byte_count=0
            cache=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'r896-inner-original'/'originals'
            cache.mkdir(exist_ok=True,parents=True);nested=cache/'r891.zip'
            with archive.open(name) as source,nested.open('wb') as dst:
                for data in iter(lambda:source.read(4<<20),b''):
                    digest.update(data);byte_count+=len(data);dst.write(data)
            if digest.hexdigest()!=ancestor['sha256'] or byte_count!=ancestor['size'] or receipt['pins']!=ancestor:
                raise ValueError('nested R891 predecessor archive/receipt differs')
            actual_r890=receipt['ancestors'][0]['receipt']
            if actual_r890['pins']!=opt['scope']['r890_complete']:
                raise ValueError('R890 parent differs')
            if [z['receipt']['pins'] for z in actual_r890['ancestors']]!=opt['scope']['originals']:
                raise ValueError('different inherited R885/R888 complete originals and real costs')
            (cache/'r891-receipt.json').write_bytes(archive.read(one('originals/r891-receipt.json')))
            small=cache/'basis-r890';small.mkdir(exist_ok=True)
            for n in names:
                if '/basis-r890/' in n and n.endswith('.npz'):
                    (small/Path(n).name).write_bytes(archive.read(n))
            keep.append(dict(member=name,bytes=byte_count,sha256=digest.hexdigest(),receipt=receipt))
        inv=[[m.filename,m.file_size,m.CRC] for m in info]
        (folder/'r892-inventory.json').write_text(json.dumps(inv,separators=(',',':')))
        report=dict(pins=row,final_member=first,checkpoint_member=ck,cost_member=cost,
                    identity=full['identity'],fee_units=len(rows),exclusive_ns=sum(v[2] for v in rows),
                    cost_sha256=hashlib.sha256(archive.read(cost)).hexdigest(),members=len(inv),ancestors=keep)
        (folder/'r892-receipt.json').write_text(json.dumps(report,sort_keys=True))
        print('R896_ORIGINAL '+json.dumps(report,sort_keys=True),flush=True)
if __name__=='__main__':main()
