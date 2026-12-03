"""Read only previously unmeasured angular integrations from a resumed positive-amplitude table."""
import csv
import json
from pathlib import Path

import amplitude_fixed_path_angular_source_4f20805d as original
from fold_K65_angular_deformed_border_4f20805d import bound

require=original.require


def signed_selection(a,p,model,rule,tmp):
    # The original loader validates the complete signed 40-point inventory and the even
    # gradients. It makes no source integration. Exclusion happens before any odd tile is built.
    fields,meta=original.original(a,p,model,rule,tmp)
    prior=p['previously_integrated']
    fine=a.base/prior['table']
    require(original.radial.sha(fine)==prior['csv_sha256'],'Different original measured azimuth table')
    previous=original.path.geom.load_signed(a.base,prior['receipt'],prior['receipt_sha256'])
    old=original.path.geom.load_signed(a.base,prior['request'],prior['request_sha256'])
    with fine.open(newline='') as stream:
        rows=list(csv.DictReader(stream))
    require(previous['fields_csv_sha256']==prior['csv_sha256'] and
            previous['points']==len(rows)==len(old['point_receipts']) and
            {r['point'] for r in rows}==set(old['point_receipts']),'Prior measured orbit coverage changed')
    for r in rows:
        name=r['point']
        v=fields.pop(name)
        require(r['x_sha256']==v['d']['field']['x_sha256'] and
                r['original_point_sha256']==old['point_receipts'][name]==p['point_receipts'][name] and
                r['even_accumulator_sha256']==v['even_npz_sha256'] and
                r['odd_accumulator_sha256'] and r['combined_gradient_sha256'],
                'An older field has no identical signed physical measurement')
    require(set(fields)==set(p['newly_read_labels']) and len(fields)==p['newly_read_count'],
            'New source azimuth scope differs from the unmeasured physical fields')
    original.write_json(a.out/'prior_angular_reuse.json',dict(previous=prior,original_fields=len(p['point_receipts']),
        reused_identical_source_orbits=len(rows),newly_integrated_source_orbits=len(fields),new_labels=sorted(fields)))
    return fields,meta


def main():
    resume=bound(original.restore,__file__=__file__)
    run=bound(original.run,__file__=__file__,restore=resume,original=signed_selection)
    bound(original.main,__file__=__file__,run=run)()


if __name__=='__main__':main()
