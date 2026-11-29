"""Verify the complete original R912 search, its archived whole R896 ancestor and the actual frozen metric."""
import argparse,hashlib,io,json,os,shutil,time,zipfile
from pathlib import Path
from urllib.request import Request,build_opener
import numpy as np
from r890_verified_completed_physical_source_archives import NoTokenRedirect,sha_file
from r885_complete_named_scientific_operands import sha,raw,put,unpack
from r912_receive_original_r896_and_thermal_ancestry import unique

def get(path,pins,repo):
    if path.exists() and path.stat().st_size==pins['size'] and sha_file(path)==pins['sha256']:return
    part=path.with_suffix('.partial')
    op=build_opener(NoTokenRedirect());url=f"https://api.github.com/repos/{repo}/actions/artifacts/{pins['artifact']}/zip"
    h=Request(url,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json',
                            'User-Agent':'R912-complete-genuine-meridional-projection'})
    for i in range(4):
        try:
            with op.open(h,timeout=180) as a,part.open('wb') as b:shutil.copyfileobj(a,b,4<<20)
            if part.stat().st_size!=pins['size'] or sha_file(part)!=pins['sha256']:raise ValueError('incomplete natural original')
            part.replace(path);return
        except (ValueError,OSError):
            if i==3:raise
            time.sleep(2**i)

def copy_member(z,name,path):
    with z.open(name) as a,path.open('wb') as b:shutil.copyfileobj(a,b,4<<20)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--request',type=Path,required=True)
    req=json.loads(ap.parse_args().request.read_bytes());sc=req['scope'];pins=sc['r912_complete']
    oldpath=Path(sc['r912_work_order']);orig=oldpath.read_bytes();old=json.loads(orig)
    if sha(orig)!=req['source_sha256'][str(oldpath)]:raise ValueError('changed original R912 work order')
    file=Path(old['common_parameters']['config']);cfg=json.loads(file.read_bytes())
    if sha(file.read_bytes())!=old['source_sha256'][str(file)]:raise ValueError('changed original R912 configuration')
    ancestor=sc['r896_complete']
    if ancestor!=old['scope']['r896_complete']:raise ValueError('wrong R896 ancestor')
    expected=sha(raw([cfg,old['source_sha256'],ancestor]))
    if expected!=pins['identity']:raise ValueError('different R912 numerical identity')
    root=Path('r912-meridional-state/originals');root.mkdir(exist_ok=True,parents=True)
    path=root/'r912.zip';get(path,pins,req['repository'])
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('duplicate original members')
        n=unique(names,'final.json');base=n[:-len('final.json')]
        full=json.loads(z.read(n));st=full['current']
        if (full['identity']!=expected or full['parent']!=ancestor or
            json.loads(z.read(base+'checkpoint.json'))!=st or
            st['fixed_target']['identity']!=cfg['target_id']):
            raise ValueError('different actual state or fixed material')
        native=Path(pins['native_path']).read_bytes()
        if sha(native)!=req['source_sha256'][pins['native_path']]:raise ValueError('different bound endpoint')
        short=dict(full);short['current']={k:v for k,v in st.items() if k not in ('ports','labels','trials','warm','parent','meshes')}
        if native.removesuffix(b'\n')!=raw(short):raise ValueError('complete and published endpoint differ')
        if len(st['labels'])!=len(st['q']) or not st['q']:raise ValueError('missing actual complete R912 state')
        costs=z.read(base+'cost.jsonl');ledger=[json.loads(v) for v in costs.splitlines()]
        tokens={v[0] for v in ledger}
        if (len(ledger)!=len(tokens) or len(ledger)!=pins['new_units'] or
            sum(v[2] for v in ledger)!=pins['exclusive_ns'] or full['new_units']!=len(ledger) or
            full['exclusive_scientific_ns']!=pins['exclusive_ns']):raise ValueError('incomplete original R912 charges')
        if {q[len(base+'units/'):-4] for q in names if q.startswith(base+'units/') and q.endswith('.npz')}!=tokens:
            raise ValueError('different full R912 unit inventory')
        digest=hashlib.sha256();size=0
        with z.open(base+'originals/r896.zip') as parent:
            for chunk in iter(lambda:parent.read(4<<20),b''):digest.update(chunk);size+=len(chunk)
        if digest.hexdigest()!=ancestor['sha256'] or size!=ancestor['size']:raise ValueError('changed whole nested R896')
        r=json.loads(z.read(base+'originals/r896-receipt.json'))
        if r['pins']!=ancestor or st['parent']['ancestor']!=r['ancestor'] or r['ancestor']['pins']!=sc['r892_complete']:
            raise ValueError('R896 or earlier R892 scientific ancestry differs')
        copy_member(z,base+'originals/paid-clocks.npz',root/'paid-clocks.npz')
        (root/'r912-cost.jsonl').write_bytes(costs)
        put(root/'r912-final.json',full)
        put(root/'r912-receipt.json',dict(pins=pins,prefix=base,units=len(ledger),ns=pins['exclusive_ns'],
            upstream=r,base_world_identity=sha(raw([cfg,ancestor['identity']])),members=len(names),
            original_exact_next=full['exact_next_operand'],original_checked_error=full['checked_error'],
            original_config=cfg,original_clock=st['parent']['clock_token'],
            original_q=st['q'],original_labels=st['labels'],original_recomputed=0,
            original_ledger_sha256=sha(costs)))

def donors(root):
    from r896_complete_two_speed_clocks_and_cone_free_waist import TwoClocks,Growth,Extrema
    from r896_complete_coaxial_world_and_two_ended_spatial_columns import Bridge
    r=json.loads((root/'r912-receipt.json').read_bytes())
    full=json.loads((root/'r912-final.json').read_bytes());st=full['current']
    if r['original_labels']!=st['labels'] or r['original_q']!=st['q']:raise ValueError('different inherited vector')
    with np.load(root/'paid-clocks.npz',allow_pickle=False) as z:
        m=json.loads(z['meta'].tobytes())
        if m['id']!=r['original_clock'] or m['identity']!=r['upstream']['pins']['identity'] or 'failure' in m:
            raise ValueError('different original R896 clock')
        paid=unpack(m['value'],z)
    clock=TwoClocks.__new__(TwoClocks);clock.left,clock.right=paid['waist']
    def restore(a):
        g=Growth.__new__(Growth);g.__dict__.update(a['data'])
        g.E=Extrema.__new__(Extrema);g.E.__dict__.update(a['envelope']);return g
    clock.inner,clock.outer=map(restore,paid['coefficients'])
    info=st['parent'];par=list(zip(map(tuple,info['labels']),map(float,info['q']),strict=True))
    old=(Bridge(par,clock),Bridge([],clock)) if any(x for _,x in par) else None
    return old,r,st

if __name__=='__main__':main()
