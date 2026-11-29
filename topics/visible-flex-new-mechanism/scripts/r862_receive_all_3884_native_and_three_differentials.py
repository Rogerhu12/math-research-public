"""R862 original terminal. Read all native bytes and every paid differential without executing a model."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
from tempfile import SpooledTemporaryFile
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_complete_first_closed_shell_native_metadata import f64, getmeta, plain, safe, sha


SOURCE = dict(run_id=46251612943, job_id=141310871173,
              head_sha='c3d651a861b9a9eb05a7eff060ceb411bde044e7',
              naturally_completed_at='2026-11-29T10:21:03Z', expected_conclusion='success',
              artifact_id=15305784705, artifact_bytes=540576915,
              artifact_sha256='37efece62cb7db9f8590728e5c89c55ffdc90c665db0d6dbd354b8b2649c895c')
REQUEST = '457a8af17639af5356ef94581ca405e0a0834b81835e9dd65c80b06b4a85841a'
FINAL = '2c9fd75201bea15ca4e74e06519cdff4265231ff27ab8f670e568512a6c5b8f4'
TAG = '46251612943-1'
COLUMN = 'r862_one_complete_two_grid_actual_column'
DIRECTION = 'r862_true_full_coordinate_check_direction'
PRODUCT = 'r862_independent_summed_physical_direction_and_column_product'
SIDE = 'r862_true_signed_material_and_geometry_all_rows'
SPECTRUM = 'r862_complete_world_and_material_singular_spectrum'


def pin(raw):
    return dict(bytes=len(raw), sha256=sha(raw))


def ledger(raw, ident):
    saved = {}; started = Counter(); done = Counter(); fees = defaultdict(lambda:dict(saved=0, failed=0, seconds=0.))
    for line in raw.splitlines():
        row = json.loads(line)
        k = row['kind']; name = k+'-'+sha(plain([ident,k,row['key']]).encode())+'.npz'
        event = row['event']
        require(event in ('start','saved','failed') and row.get('run',TAG)==TAG, 'invalid natural event')
        if event=='start':
            started[name]+=1
        else:
            require(name==row['file'] and row['seconds']>=0, 'bad semantic unit key')
            done[name]+=1; fees[k][event]+=1; fees[k]['seconds']+=row['seconds']
            if event=='saved':
                require(name not in saved, 'duplicate native saved unit')
                saved[name]=row
    require(started==done and len(saved)==3884, 'incomplete natural ledger')
    return saved,dict(fees)


def scan(z, req, out):
    infos=z.infolist(); names=[safe(i) for i in infos]; ns=set(names)
    require(len(ns)==len(names), 'duplicate original archive members')
    roots=[n[:-len('final.json')] for n in names if n.rsplit('/',1)[-1]=='final.json']
    roots=[p for p in roots if {p+'cost.jsonl',p+'continuation.json',p+'input-identity.json',
           p+'original-r860-compact/complete-r860-natural-provider.json'}<=ns]
    require(len(roots)==1,'R862 native root not unique'); pre=roots[0]
    def raw(name):return z.read(pre+name)
    final=raw('final.json')
    require(len(final)==48626 and final.endswith(b'\n') and sha(final[:-1])==FINAL,'different original terminal')
    end=json.loads(final); state=end['actual']; ident=end['identity']
    require(end['error'] is None and end['next'] is None and state==json.loads(raw('continuation.json'))
            and end['paid_total']==3884 and state['accepted']==0 and state['frozen'] is None
            and state['stage']==3 and state['current'] is None, 'different finished original schedule')
    identity=json.loads(raw('input-identity.json')); require(sha(plain(identity).encode())==ident
            and identity['scientific']==req['scope']['scientific_bindings'],'different scientific identity')
    parent=raw('original-r860-compact/complete-r860-natural-provider.json')
    require(pin(parent)==req['scope']['completed_r860_provider'] and end['original_R860']['units']==3904
            and end['original_R855_units']==33 and json.loads(parent)['paid_total']==3904,'different parent')
    journal=raw('cost.jsonl'); saved,fees=ledger(journal,ident)
    hist=state['history']; counts=[106,198,506]
    require(len(hist)==3 and f64(state['q'])==hist[-1]['q'],'missing complete retained original vector')
    for h,n in zip(hist,counts,strict=True):
        require(h['accepted']==0 and h['stop']=='complete_real_field_differential_unverified'
                and len(h['records'])==1 and h['records'][0]['active_count']==n
                and h['records'][0]['trial_count']==0 and f64(h['inputq'])==h['q'], 'different original model frontier')
    inv={}; seen=set()
    for info in sorted(infos,key=lambda x:x.header_offset):
        name=info.filename
        if info.is_dir():continue
        unit=name.startswith(pre+'units/')
        rec=None
        if unit:
            short=name[len(pre+'units/'):]; require(short in saved and short not in seen, 'unrecognized native unit')
            rec=saved[short];seen.add(short)
        h=hashlib.sha256();size=0
        with SpooledTemporaryFile(max_size=2**20) as spool:
            with z.open(info) as stream:
                for b in iter(lambda:stream.read(2**20),b''):
                    size+=len(b);h.update(b)
                    if unit:spool.write(b)
            require(size==info.file_size,'short original member')
            if unit:
                meta=getmeta(spool)
                require(meta['id']==ident and meta['run']==TAG and meta['key']==rec['key']
                    and meta['kind']==rec['kind'] and meta['seconds']==rec['seconds']
                    and rec['bytes']==size, 'native NPZ differs from ledger: '+name)
            inv[name]=dict(bytes=size,sha256=h.hexdigest(),crc32=info.CRC)
    require(seen==saved.keys(), 'ledger contains absent native arrays')
    def member(kind,key):
        short=kind+'-'+sha(plain([ident,kind,key]).encode())+'.npz'
        require(short in saved,'missing original native '+kind)
        return short
    models=[]
    for stage,n in zip(hist,counts,strict=True):
        qid=stage['q']; matches=[r for r in saved.values() if r['kind']==SPECTRUM and r['key'][1]==qid
            and len(r['key'][2])==n];require(len(matches)==1,'old spectrum not unique')
        base=matches[0]['key']
        cols=[member(COLUMN,base+[i]) for i in base[2]]
        checks=[]
        for c in stage['records'][0]['checked']:
            seed=c['seed']; ck=base+[seed]
            checks.append(dict(seed=seed,direction=member(DIRECTION,ck),product=member(PRODUCT,ck),
                pairs=[[member(SIDE,ck+[float(h),sign]) for sign in (-1,1)] for h in c['steps']],
                literal_checks=c))
        models.append(dict(stage=stage['stage'],q=qid,key=base,columns=cols,spectrum=matches[0]['file'],checks=checks))
    def save(file,raw):
        (out/file).write_bytes(raw);return pin(raw)
    index=save('all-original-member-inventory.json',(plain(inv)+'\n').encode())
    for name in ('final.json','continuation.json','input-identity.json','cost.jsonl'):
        save(name,raw(name))
    save('complete-r860-natural-provider.json',parent)
    table=save('all-original-models-and-signed-material-units.json',(plain(models)+'\n').encode())
    return dict(source=SOURCE,identity=ident,native_root=pre,native_final=pin(final),cost=pin(journal),inventory=index,
        model_index=table,original=pin(parent),paid_total=len(saved),cost_by_kind=fees,
        original_R860=end['original_R860'],original_R855_cost=end['original_R855_cost'],original_R855_units=33,
        original_science=end['current_allocation_science'],members=len(inv),expanded_bytes=sum(x['bytes'] for x in inv.values()),
        stages=[dict(q=m['q'],columns=len(m['columns']),seeds=[v['seed'] for v in m['checks']]) for m in models],
        terminal=True,accepted=0,trial_count=0,next=None,new_differentials=0,new_scientific_units=0,old_log_reads=0)


def main():
    p=argparse.ArgumentParser();p.add_argument('--request',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path);a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'registered public transport required')
    src=a.request.read_bytes();req=json.loads(src)
    require(len(req['source_sha256'])==75 and sha(src)==REQUEST, 'wrong actual 75-source request')
    temp=a.out.with_name(a.out.name+'.receiving');require(not temp.exists() and not a.out.exists(),'ambiguous destination')
    temp.mkdir(parents=True);space(temp,3*SOURCE['artifact_bytes']+2**30)
    original=temp/'original.zip';transport=receive(SOURCE,original)
    with ZipFile(original) as z:rep=scan(z,req,temp)
    rep['transport']=transport;rep['request_sha256']=REQUEST
    body=(plain(rep)+'\n').encode();(temp/'complete-r862-original-provider.json').write_bytes(body)
    temp.rename(a.out)
    print('R862_NATURAL_ORIGINAL_DIFFERENTIAL_METADATA',plain(dict(provider=pin(body),original=SOURCE,
        models=rep['stages'],journal=rep['cost'],inventory=rep['inventory'],paid_total=3884,
        native_final=rep['native_final'],model_index=rep['model_index'],new_science=0)),flush=True)


if __name__=='__main__':main()
