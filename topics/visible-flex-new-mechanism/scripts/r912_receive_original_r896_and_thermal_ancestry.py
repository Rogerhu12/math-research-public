"""The complete natural R896 parent, including its immutable R892 archive and the originally paid clocks."""
import argparse,hashlib,json,os,shutil,time,zipfile
from pathlib import Path
from urllib.request import Request,build_opener
from r890_verified_completed_physical_source_archives import NoTokenRedirect,sha_file
from r885_complete_named_scientific_operands import sha,raw,put

def unique(names,suffix):
    found=[n for n in names if n==suffix or n.endswith('/'+suffix)]
    if len(found)!=1:raise ValueError('expected one original archive member '+suffix)
    return found[0]

def main():
    p=argparse.ArgumentParser();p.add_argument('--request',type=Path,required=True)
    req=json.loads(p.parse_args().request.read_bytes())
    pins=req['scope']['r896_complete'];ancestor=req['scope']['r892_complete']
    root=Path('r912-paid-state/originals');root.mkdir(exist_ok=True,parents=True)
    path=root/'r896.zip';part=root/'r896.partial'
    if not path.exists() or path.stat().st_size!=pins['size'] or sha_file(path)!=pins['sha256']:
        op=build_opener(NoTokenRedirect())
        url=f"https://api.github.com/repos/{req['repository']}/actions/artifacts/{pins['artifact']}/zip"
        src=Request(url,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json',
                                 'User-Agent':'original-R912-stage'})
        for attempt in range(4):
            try:
                with op.open(src,timeout=160) as inp,part.open('wb') as dst:shutil.copyfileobj(inp,dst,4<<20)
                if part.stat().st_size!=pins['size'] or sha_file(part)!=pins['sha256']:
                    raise ValueError('whole archive size or SHA mismatch')
                part.replace(path);break
            except (OSError,ValueError):
                if attempt==3:raise
                time.sleep(2**attempt)
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('original R896 archive has duplicate names')
        final=unique(names,'final.json');ck=unique(names,'checkpoint.json');fees=unique(names,'cost.jsonl')
        out=json.loads(z.read(final));st=json.loads(z.read(ck))
        if out['identity']!=pins['identity'] or st!=out['current'] or out['original_complete']!=ancestor:
            raise ValueError('full R896 state or original thermal parent mismatch')
        source=Path(pins['native_path']).read_bytes()
        if sha(source)!=req['source_sha256'][pins['native_path']]:raise ValueError('unbound original published endpoint')
        short=dict(out);short['current']={k:v for k,v in st.items() if k not in ('trials','warm','labels','models','parent','frozen')}
        short['frozen_identity']=None if st.get('frozen') is None else st['frozen']['identity']
        if source.removesuffix(b'\n')!=raw(short):raise ValueError('original full/printed endpoint differs')
        rows=[json.loads(v) for v in z.read(fees).splitlines()]
        if (len(rows)!=len(set(t[0] for t in rows)) or len(rows)!=pins['new_units'] or
                sum(t[2] for t in rows)!=pins['exclusive_ns'] or
                out['new_units']!=len(rows) or out['exclusive_scientific_ns']!=pins['exclusive_ns']):
            raise ValueError('R896 complete fee ledger mismatch')
        name_set=set(names);base=final[:-len('final.json')]
        for token,kind,ns,err in rows:
            if base+'units/'+token+'.npz' not in name_set:
                raise ValueError('missing paid R896 unit '+token)
        nr=unique(names,'originals/r892-receipt.json');nested=json.loads(z.read(nr))
        if nested['pins']!=ancestor or st['parent']['receipt']!=nested:raise ValueError('nested original ledger receipt mismatch')
        digest=hashlib.sha256();total=0;nn=unique(names,'originals/r892.zip')
        with z.open(nn) as f:
            for chunk in iter(lambda:f.read(4<<20),b''):digest.update(chunk);total+=len(chunk)
        if total!=ancestor['size'] or digest.hexdigest()!=ancestor['sha256']:raise ValueError('nested R892 bytes changed')
        token=sha(raw([out['identity'],'both_exact_schedule_parent_functions_and_numeric_Darboux_debits',[]]))
        clock=unique(names,'units/'+token+'.npz');(root/'paid-clocks.npz').write_bytes(z.read(clock))
        if len(st['labels'])!=len(st['q']):raise ValueError('actual original terminal parameter vector mismatch')
        put(root/'r896-receipt.json',dict(pins=pins,ancestor=nested,final_member=final,clock_token=token,
            paid_original_units=len(rows),paid_original_exclusive_ns=sum(t[2] for t in rows),
            full_member_count=len(names),original_failed=out['checked_error'],
            exact_next=out['exact_next_operand'],native_ended_lf=source.endswith(b'\n'),original_recomputed=0))

def parent(root,pins):
    import numpy as np
    from r885_complete_named_scientific_operands import unpack
    from r896_complete_two_speed_clocks_and_cone_free_waist import TwoClocks,Growth,Extrema
    base=root/'originals';rec=json.loads((base/'r896-receipt.json').read_bytes())
    if rec['pins']!=pins:raise ValueError('different complete R896 source')
    with zipfile.ZipFile(base/'r896.zip') as z:
        full=json.loads(z.read(rec['final_member']));st=full['current']
    with np.load(base/'paid-clocks.npz',allow_pickle=False) as z:
        meta=json.loads(z['meta'].tobytes())
        if meta['id']!=rec['clock_token'] or meta['identity']!=pins['identity'] or 'failure' in meta:
            raise ValueError('different original paid clock calculation')
        paid=unpack(meta['value'],z)
    clock=TwoClocks.__new__(TwoClocks);clock.left,clock.right=paid['waist']
    def restore(r):
        g=Growth.__new__(Growth);g.__dict__.update(r['data'])
        g.E=Extrema.__new__(Extrema);g.E.__dict__.update(r['envelope']);return g
    clock.inner,clock.outer=map(restore,paid['coefficients'])
    return clock,list(zip(map(tuple,st['labels']),map(float,st['q']),strict=True)),dict(
        pins=pins,ancestor=rec['ancestor'],paid_units=rec['paid_original_units'],
        paid_ns=rec['paid_original_exclusive_ns'],clock_token=rec['clock_token'],accepted=st['accepted'],
        labels=st['labels'],q=st['q'],frozen=st['frozen'],actual_next=st['next'],
        checks=st.get('operator',{}).get('checks'),error=full['checked_error'])

if __name__=='__main__':main()
