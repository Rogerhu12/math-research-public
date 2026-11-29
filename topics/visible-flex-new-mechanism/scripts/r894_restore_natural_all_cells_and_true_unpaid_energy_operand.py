"""Restore the complete naturally finished R894 84-binding calculation before resuming its exact operand."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import receive, require
from r885_complete_named_scientific_operands import put, raw, sha
from r894_receive_original_thermal_world_for_top_boundary import ROOT, unique


def restore(request):
    req=json.loads(request.read_bytes())
    spec=req['scope']['resume_source']
    out=ROOT/'originals'
    out.mkdir(parents=True,exist_ok=True)
    archive=out/'complete-r894-original-84.zip'
    transport=receive(spec,archive)
    put(out/'complete-r894-original-84-transport.json',transport)
    original=Path(req['scope']['original_actual_request'])
    endpoint=Path(req['scope']['original_actual_native'])
    bindings=req['source_sha256']
    require(sha(original.read_bytes())==bindings[str(original)] and sha(endpoint.read_bytes())==bindings[str(endpoint)],
            'published original request or native differs')
    old=json.loads(original.read_bytes())
    require(len(old['source_sha256'])==84 and all(bindings[k]==v for k,v in old['source_sha256'].items()),
            'original complete scientific bindings differ')
    fund=out/'r894-top84'
    fund.mkdir(exist_ok=True)
    with ZipFile(archive) as z:
        names=z.namelist()
        require(len(names)==len(set(names)),'duplicate names in the complete original')
        ck=unique(names,'checkpoint.json');base=ck[:-len('checkpoint.json')]
        receipt=z.read(base+'originals/five-complete-sources.json')
        old_config=json.loads(Path(old['common_parameters']['config']).read_bytes())
        ident=sha(raw([old_config,old['source_sha256'],json.loads(receipt)]))
        final=z.read(base+'final.json')
        require(ident==spec['science_identity'] and json.loads(final)==json.loads(endpoint.read_bytes())
                and final==endpoint.read_bytes(),'different actual full original terminal')
        native=json.loads(final);state=json.loads(z.read(ck))
        require(state['identity']==ident==native['identity'] and state['selected']==native['selected']==[8,6]
                and state['calls']==native['completed_tree_queries']==21864 and not state['last_complete']
                and state['finite']==native['finite'] and state['status']==native['status'],
                'different full checkpoint or chosen probes')
        for i,tree in state['trees'].items():
            require(tree['id']==native['finite'][i]['bounds_id'] and
                    dict(leaves=len(tree['leaves']),pending=len(tree['pending']))==native['covered_trees'][i],
                    'different original complete tree')
        fees=z.read(base+'cost.jsonl');ledger=[json.loads(line) for line in fees.splitlines()]
        ids={row[0] for row in ledger}
        units={n[len(base+'units/'):-4]:n for n in names if n.startswith(base+'units/') and n.endswith('.npz')}
        require(set(units)==ids and len(ids)==len(ledger)==native['new_units']==spec['scientific_units']
                and sum(row[2] for row in ledger)==native['exclusive_scientific_ns']==spec['scientific_ns'],
                'original entire atomic ledger differs')
        next_op=native['unpaid_named_operand']
        require(next_op==spec['exact_next'] and sha(raw([ident,*next_op])) not in ids,
                'first explicitly unpaid operand differs')
        require(all(len(tok)==64 and all(c in '0123456789abcdef' for c in tok) for tok in ids),'invalid original unit path')
        entries=json.loads(receipt)['reports']
        require(native['inherited_fees']=={k:[v['units'],v['exclusive_ns']] for k,v in entries.items()},
                'different five inherited full charge ledgers')
        anc=old['scope']['R892_source'];dig=hashlib.sha256();nbytes=0
        with z.open(base+'originals/r892.zip') as f:
            for block in iter(lambda:f.read(4<<20),b''):
                nbytes+=len(block);dig.update(block)
        require(nbytes==anc['bytes'] and dig.hexdigest()==anc['sha256'],'different complete five-source archive')
        for name in ('five-complete-sources.json','r891-checkpoint.json','r892-checkpoint.json'):
            (out/name).write_bytes(z.read(base+'originals/'+name))
        (fund/'checkpoint.json').write_bytes(z.read(ck))
        (fund/'final.json').write_bytes(final);(fund/'cost.jsonl').write_bytes(fees)
        d=ROOT/'units';d.mkdir(exist_ok=True)
        for tok,member in units.items():
            with z.open(member) as f,(d/(tok+'.npz')).open('xb') as target:shutil.copyfileobj(f,target)
        put(fund/'whole-original-members.json',
            [[m.filename,m.file_size,m.compress_size,m.CRC] for m in z.infolist()])
        put(fund/'receipt.json',dict(identity=ident,members=len(names),state=sha(z.read(ck)),ledger=sha(fees),
             original_native=sha(final),official=spec,ancestor=anc,original_new=len(ids),
             original_exclusive_ns=sum(row[2] for row in ledger),old_log_reads=0,old_scientific_evaluations=0))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--request',required=True,type=Path)
    restore(p.parse_args().request)
