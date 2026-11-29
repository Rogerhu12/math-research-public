"""Administrative transport and exact donor scientific addresses for the R859 continuation."""
import argparse
import json
import os
from pathlib import Path
import shutil
import zipfile
from completed_artifact_prefetch_20261128 import receive,require
from r858_receive_the_completed_Enneper_compact import safe,digest


def main():
    p=argparse.ArgumentParser();p.add_argument('--request',required=True,type=Path)
    req=json.loads(p.parse_args().request.read_bytes());pin=req['scope']['completed_r858_artifact']
    require(os.environ.get('GITHUB_ACTIONS')=='true','original bytes belong on Actions')
    d=Path('completed-r858-shared-Enneper-input');tmp=d.with_name(d.name+'.receiving')
    require(not d.exists() and not tmp.exists(),'ambiguous paid R858 input')
    tmp.mkdir();archive=tmp/'original.zip';transfer=receive(pin,archive)
    with zipfile.ZipFile(archive) as z:
        entries={safe(v):v for v in z.infolist()};require(len(entries)==len(z.infolist()),'duplicate members')
        ledgers=[k for k in entries if k=='cost.jsonl' or k.endswith('/cost.jsonl')]
        require(len(ledgers)==1,'unique natural ledger required');prefix=ledgers[0][:-len('cost.jsonl')]
        costs=z.read(ledgers[0]);rows=[json.loads(l) for l in costs.splitlines()]
        report={};selected={}
        for name in ('cost.jsonl','input-identity.json','partial-readout.json','final.json','verified-python-source-bindings.json'):
            if prefix+name not in entries:continue
            raw=z.read(prefix+name);(tmp/name).write_bytes(raw);report[name]=dict(bytes=len(raw),sha256=digest(raw))
        required={'cost.jsonl','input-identity.json'}
        require(required<=report.keys(),'missing scientific identity or ledger')
        for r in rows:
            if r.get('event')!='saved':continue
            if r['kind'] not in ('R858_exact_shared_fourier_mode','R858_missing_structural_constants_of_original_frozen_g',
                                 'R858_every_original_knot_and_full_spatial_change_budget','R858_actual_positive_material_piece_and_integral','R858_true_static_half_meridian_integral'):continue
            member='units/'+r['file']
            require(PureName(r['file']) and prefix+member in entries and member not in selected,'missing or duplicate paid operand')
            raw=z.read(prefix+member);p=tmp/member;p.parent.mkdir(exist_ok=True);p.write_bytes(raw)
            selected[member]=dict(kind=r['kind'],key=r['key'],bytes=len(raw),sha256=digest(raw))
    (tmp/'r859-administrative-receipt.json').write_text(json.dumps(
        dict(archive=pin,transport=transfer,documents=report,donor_units=selected,
             complete_events=len(rows),scientific_evaluations=0,original_logs_requested=0),
        sort_keys=True,allow_nan=False))
    archive.unlink();tmp.rename(d)


def PureName(filename):
    return bool(filename and filename==Path(filename).name and '/' not in filename and chr(92) not in filename)


if __name__=='__main__':main()
