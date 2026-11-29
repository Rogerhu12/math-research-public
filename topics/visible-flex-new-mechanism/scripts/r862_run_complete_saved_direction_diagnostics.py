"""Newly charged R862 attribution of every original signed check. Preserve each original native file."""
import argparse
import json
import os
from pathlib import Path
import time
from zipfile import ZipFile

from r851_native_paid_book import Book, ClockStop, plain, save_json, sha
from r862_locate_original_signed_field_and_clock_discrepancies import Native, inspect


def main():
    p=argparse.ArgumentParser()
    for k in ('request-path','parent','state'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('registered public diagnostic allocation only')
    req=json.loads(a.request_path.read_bytes())
    for path,digest in req['source_sha256'].items():
        if sha(Path(path).read_bytes())!=digest:raise ValueError('different bound source '+path)
    def read(name):return json.loads((a.parent/name).read_bytes())
    report=read('complete-r862-original-provider.json')
    models=read('all-original-models-and-signed-material-units.json')
    inventory=read('all-original-member-inventory.json')
    if not (report['paid_total']==3884 and len(models)==3 and [len(m['columns']) for m in models]==[106,198,506]):
        raise ValueError('different original model inventory')
    book=Book(a.state,dict(definition='R862 actual signed rows, full field and root-control discrepancy',
         source=report['identity'],source_zip=report['source']['artifact_sha256'],
         original_model_index=report['model_index'],science_source=req['scope']['diagnostic_scientific_bindings']),
         req['scope']['scientific_seconds'])
    all_rows=[];err=None;kind='complete_original_discrepancy_attribution';received=0
    with ZipFile(a.parent/'original.zip') as z:
        parent=Native(z,report,inventory)
        try:
            for m in models:
                for j,c in enumerate(m['checks']):
                    for k,h in enumerate(c['literal_checks']['steps']):
                        key=[report['identity'],m['stage'],m['q'],c['seed'],h,c['product'],c['pairs'][k]]
                        item=book.unit('r862_original_signed_geometry_and_clock_three_term_discrepancy',key,
                                       lambda:inspect(parent,m,j,k))
                        all_rows.append(item)
        except ClockStop:
            kind='paid_partial'
        except Exception as e:
            import traceback
            traceback.print_exc();err=repr(e);kind='diagnostic_error'
        received=parent.byte_reads
    out=dict(kind=kind,error=err,identity=book.ident,diagnostic_units=len(book.index),results=all_rows,
        complete_original_preserved=True,
        original_retained_units=report['paid_total'],parent_R860=report['original_R860'],
        parent_R855_units=report['original_R855_units'],parent_R855_fee=report['original_R855_cost'],
        original_new_science=report['original_science'],original_spectra=3,original_full_columns=810,
        new_columns=0,new_spectra=0,new_full_signed_trials=0,original_next=None,
        new_scientific_seconds=book.sci,new_archive_io_seconds=book.io,
        original_native_bytes_read=received,elapsed=time.monotonic()-book.start,
        next=book.next if kind=='paid_partial' else None,qualification=False)
    save_json(book.root/'diagnostic.json',out)
    brief=[dict(stage=r['stage'],seed=r['seed'],step=r['step'],old_check=r['old_check'],
                components_l2=r['components_l2'],discrepancy_l2=r['discrepancy_l2']) for r in all_rows]
    print('R862_ORIGINAL_TRUE_FIELD_DIAGNOSTIC',plain({k:v for k,v in out.items() if k!='results'}),
        'SIGNED_DIRECTION_COMPONENTS',plain(brief),flush=True)
    if err:raise SystemExit(1)


if __name__=='__main__':main()
