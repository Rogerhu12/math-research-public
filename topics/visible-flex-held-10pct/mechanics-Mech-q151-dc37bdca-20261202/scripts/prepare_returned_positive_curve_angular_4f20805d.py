"""Freeze an odd-half-grid check using the actual even gradients and signed physical path table."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def signature(data):return hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()


def need(v,message):
    if not v:raise ValueError(message)


def read(base,name,sha):
    path=base/name
    need(digest(path)==sha,'Signed input changed: '+name)
    return json.loads(path.read_bytes())


def prepared(base,received,prior,measured=None):
    p=json.loads((base/received).read_bytes())
    original=json.loads((base/prior).read_bytes())
    run,att,case,_,_=p['producer'].split('/')
    prefix=f'results/runs/{run}/extension-{att}-{case}/'
    mf=read(base,prefix+'run.json',p['manifest_sha256'])
    files=mf['outputs']
    summary=read(base,prefix+'output/path_summary.json',p['summary_sha256'])
    meta=read(base,prefix+'output/source.json',files['source.json']['sha256'])
    plan=read(base,p['physical_plan'],p['physical_plan_sha256'])
    axes=read(base,original['G5_coordinates'],original['G5_coordinates_sha256'])
    need(summary['complete'] and summary['contract']==meta['contract'] and
         meta['parameter_sha256']==p['physical_plan_sha256'] and mf['case']==case and mf['solver_step']=='success',
         'Complete registered path required')
    layout=signature(dict(contract=meta['contract'],rule=axes['axes'],geometry=meta['source_layout']))
    expected={};raw_ids={}
    for label,row in summary['states'].items():
        if not row['chain_source_qualified']:continue
        d=read(base,prefix+'output/'+row['result'],row['result_sha256'])
        state=d['field']
        need(row['field']==state and d['source_stationarity_both'] and
             files[state['member']]['npy_raw_payload_sha256']['x.npy']==state['x_sha256'] and
             files[state['member']]['sha256']==state['npz_sha256'],'Missing genuine equilibrium '+label)
        bank=signature(dict(layout=layout,x=state['x_sha256'],h=d['h_mm']))
        root='G5_corrected/'+bank+'/'
        need(root+'cursor.json' in files and root+'source_block_556.npz' in files,
             'Reference rule differs from original saved even quadrature '+label)
        expected[label]=row['result_sha256'];raw_ids[label]=(state['x_sha256'],files[root+'source_block_556.npz']['sha256'])
    need(expected and len(expected)==len(summary['states']),'A requested path has an unresolved source state')
    ref=dict(producer=p['producer'],revision=p['source_sha'],entry_sha256=p['script_sha256'],manifest_sha256=p['manifest_sha256'],
             source_sha256=files['source.json']['sha256'],summary_sha256=p['summary_sha256'])
    q=dict(original,parent=ref,physical_plan=p['physical_plan'],physical_plan_sha256=p['physical_plan_sha256'],
           expected_measured_fields=len(expected),point_receipts=expected)
    if measured:
        old=json.loads((base/measured).read_bytes())
        op=old['path']+'/output/'
        sp=op+'angular_path_summary.json';table=op+'angular_path_fields.csv'
        used=json.loads((base/sp).read_bytes())
        need(used['fields_csv_sha256']==digest(base/table),'Different originally measured angular table')
        with (base/table).open(newline='') as f:rows=list(csv.DictReader(f))
        need(len(rows)==used['points']==len(original['point_receipts']) and
             {r['point'] for r in rows}==set(original['point_receipts']),'Different old measurement inventory')
        for r in rows:
            label=r['point']
            need(original['point_receipts'][label]==expected[label]==r['original_point_sha256'] and
                 (r['x_sha256'],r['even_accumulator_sha256'])==raw_ids[label],
                 'A claimed reusable point, gradient or physical state has changed: '+label)
        retained=sorted(set(q['point_receipts'])-set(original['point_receipts']))
        need(retained,'No new angular integrations requested')
        q.update(previously_integrated=dict(receipt=sp,receipt_sha256=digest(base/sp),table=table,
            csv_sha256=used['fields_csv_sha256'],request=prior,request_sha256=digest(base/prior)),
            newly_read_count=len(retained),newly_read_labels=retained)
        for k in ('scripts/amplitude_fixed_path_angular_source_4f20805d.py','scripts/amplitude_previously_unread_path_angles_4f20805d.py'):
            q['operators'][k]=digest(base/k)
    return q


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--received',required=True)
    ap.add_argument('--angular-template',required=True)
    ap.add_argument('--old-angles')
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    plan=prepared(a.base,a.received,a.angular_template,a.old_angles)
    a.out.write_text(json.dumps(plan,indent=2)+'\n')


if __name__=='__main__':main()
