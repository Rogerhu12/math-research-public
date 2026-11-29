"""Restore the entire failed R897 allocation and its last saved world without starting scientific work."""
import argparse,hashlib,json,os,shutil,time,zipfile
from pathlib import Path
from urllib.request import Request,build_opener
import numpy as np
from r890_verified_completed_physical_source_archives import NoTokenRedirect,sha_file
from r885_complete_named_scientific_operands import sha,raw,put,aid
from r897_receive_the_complete_coaxial_world_and_its_paid_clocks import unique
from r897_two_unfilled_wings_and_shared_endpoint_material_jets import geometry_controls
from fractions import Fraction as Q

def get(path,pins,repo):
    if path.exists() and path.stat().st_size==pins['size'] and sha_file(path)==pins['sha256']:return
    part=path.with_suffix('.partial')
    op=build_opener(NoTokenRedirect());url=f"https://api.github.com/repos/{repo}/actions/artifacts/{pins['artifact']}/zip"
    h=Request(url,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json',
                            'User-Agent':'R897-whole-paid-failure-continuation'})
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
    ap=argparse.ArgumentParser();ap.add_argument('--request',type=Path,required=True);req=json.loads(ap.parse_args().request.read_bytes())
    sc=req['scope'];pins=sc['r897_failed'];r896=sc['r896_complete']
    official_path=Path(pins['receipt_path']);official_bytes=official_path.read_bytes()
    if sha(official_bytes)!=req['source_sha256'][str(official_path)]:raise ValueError('unbound failure receipt')
    official=json.loads(official_bytes)
    if (official['whole']!=dict(artifact_id=pins['artifact'],bytes=pins['size'],sha256=pins['sha256'])
        or (official['run_id'],official['job_id'],official['head_sha'],official['conclusion'])!=(pins['run'],pins['job'],pins['head'],'failure')
        or official['scientific_terminal_marker_present'] or "unsupported operand type(s) for /: 'Fraction' and 'I'" not in official['traceback']):
        raise ValueError('different official natural failure')
    old_path=Path(sc['failed_request_path']);old_bytes=old_path.read_bytes()
    if official['original_actual_request']['path']!=str(old_path) or sha(old_bytes)!=official['original_actual_request']['sha256']:
        raise ValueError('different real failed work order')
    if sha(old_bytes)!=req['source_sha256'][str(old_path)]:raise ValueError('different failed original request')
    old=json.loads(old_bytes);cfg_path=Path(old['common_parameters']['config']);cfg=json.loads(cfg_path.read_bytes())
    if sha(cfg_path.read_bytes())!=old['source_sha256'][str(cfg_path)]:raise ValueError('altered original config')
    if old['scope']['r896_complete']!=r896 or old['scope']['r892_complete']!=sc['r892_complete']:
        raise ValueError('original scientific ancestry mismatch')
    ident=sha(raw([cfg,old['source_sha256'],r896,sc['r892_complete']]))
    root=Path('r897-repaired-state');base=root/'originals';base.mkdir(parents=True,exist_ok=True)
    path=base/'failed-r897.zip';get(path,pins,req['repository'])
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('duplicate original archive member')
        ck=unique(names,'checkpoint.json');pr=ck[:-len('checkpoint.json')]
        st=json.loads(z.read(ck));who=json.loads(z.read(pr+'identity.json'))
        if who!=dict(identity=ident,source_sha256=old['source_sha256'],parent=r896):
            raise ValueError('different original allocation identity')
        if (st['next']!=['true two-port interval read and floating six-jet debit',0] or st.get('initial_ports_attempted')
            or len(st['q'])!=len(st['labels']) or not st['warm'] or st['level']!=0 or st['it']!=0):
            raise ValueError('different original scientific checkpoint')
        costs=z.read(pr+'cost.jsonl');ledger=[json.loads(line) for line in costs.splitlines()]
        tokens=set();groups={}
        for token,kind,ns,error in ledger:
            if token in tokens or not isinstance(ns,int) or ns<0:raise ValueError('inconsistent original fee row')
            tokens.add(token)
            with z.open(pr+'units/'+token+'.npz') as zf:
                import io
                with np.load(io.BytesIO(zf.read()),allow_pickle=False) as inner:
                    meta=json.loads(inner['meta'].tobytes())
            if meta['id']!=token or meta['identity']!=ident or meta['kind']!=kind or sha(raw([ident,kind,meta['key']]))!=token or meta['scientific_ns']!=ns or meta.get('failure')!=error:
                raise ValueError('old unit/fee/identity mismatch')
            groups[kind]=groups.get(kind,0)+1
        files={n[len(pr+'units/'):-4] for n in names if n.startswith(pr+'units/') and n.endswith('.npz')}
        if files!=tokens or not tokens:raise ValueError('original paid inventory is incomplete')
        if pr+'final.json' in set(names):raise ValueError('unexpected natural complete final for a TypeError termination')
        pinfo=st['parent'];rec=json.loads(z.read(pr+'originals/r896-receipt.json'))
        if pinfo['pins']!=r896 or rec['pins']!=r896 or rec['ancestor']!=pinfo['ancestor']:
            raise ValueError('different original R896 or nested R892 receipt')
        digest=hashlib.sha256();size=0
        with z.open(pr+'originals/r896.zip') as original:
            for chunk in iter(lambda:original.read(4<<20),b''):digest.update(chunk);size+=len(chunk)
        if size!=r896['size'] or digest.hexdigest()!=r896['sha256']:raise ValueError('nested original R896 bytes changed')
        for n in ('r896-receipt.json','paid-clocks.npz'):copy_member(z,pr+'originals/'+n,base/n)
        copy_member(z,pr+'checkpoint.json',base/'failed-checkpoint.json')
        (base/'failed-cost.jsonl').write_bytes(costs)
        vx,vy,coeff=geometry_controls((list(map(tuple,st['labels'])),np.asarray(st['q'],float)))
        token=[str(Q.from_float(float(vx))),str(Q.from_float(float(vy))),
                [[j,str(Q.from_float(float(a))),str(Q.from_float(float(b)))] for j,a,b in coeff]]
        n=cfg['certified_panels'];operand=['outward_shared_primitive_of_cone_deck_motion',[token,n,0,min(n,16)]]
        if sha(raw([ident,*operand])) in tokens:raise ValueError('failure operand already has an original scientific result')
        put(base/'failed-receipt.json',dict(pins=pins,identity=ident,prefix=pr,original_count=len(ledger),
            original_ns=sum(x[2] for x in ledger),groups=groups,original_cost_sha256=sha(costs),members=len(names),
            first_unpaid=operand,checkpoint_q=aid(st['q']),original_checkpoint_sha256=sha(z.read(ck)),
            has_final=False,nested=rec,no_old_scientific_evaluation=True))

if __name__=='__main__':main()
