"""Read the original H040 field and optional verified shoulder geometry counters."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import contact_H040_soft_free270_continue_the_original_trials_with_checked_64_angle_geometry_4f20805d as source
import read_H040_soft_free270_original_fine_gram_field_and_shoulder_spline_measurements_4f20805d as spline
import read_H040_soft_free270_original_material_field_and_shoulder_Fourier_tables_4f20805d as legacy

HERE=Path(__file__).resolve()
SCHEMA='q151-read-H040-fine-gram-verified-64-angle-geometry-v1'
PREVIOUS=['scripts/read_H040_soft_free270_original_material_field_and_shoulder_Fourier_tables_4f20805d.py',
          '9c0ff0d8060b2f606ceea6bfce953ace3a8a4904fb5905e35870a8eb3bb35cac']
OBSERVATION='H040_verified_64_angle_geometry_during_original_material_trials.json'


def summarize(book,registration,archive):
    candidates={}
    for name in book.names:
        m=spline.TRAVERSAL.fullmatch(name)
        if m:
            rank=(m[2] is None,int(m[2] or '0'))
            candidates.setdefault(int(m[1]),[]).append((rank,name))
    rows=[]
    fields=('guard_calls','bitwise_equal_calls','original_calls','fast_calls')
    totals={key:0 for key in fields}
    for seq,entries in sorted(candidates.items()):
        for _,name in sorted(entries,reverse=True):
            page,ref=book.doc(name)
            if page.get('run_id')!=str(archive['run_id']) or page.get('source_commit')!=archive['source_commit']:
                continue
            v=page.get('verified_shoulder_batch')
            row=dict(traversal=seq,source=ref,cursor=[page.get('start_cursor'),page.get('last_committed')],
                     available=isinstance(v,dict))
            if isinstance(v,dict):
                source.check(v['guard']==source.BATCH and type(v['active']) is bool and
                             all(type(v[k]) is int and v[k]>=0 for k in fields) and
                             v['bitwise_equal_calls']<=v['guard_calls'] and
                             (v['active']==(v['mode']=='verified_64_angle')) and
                             v['mode'] in ('original','original_four_tables','verified_64_angle'),
                             'Different optional actual geometry counters')
                row['observed']=v
                for k in fields:
                    totals[k]+=v[k]
            rows.append(row)
            break
    return dict(physical_archive=archive,entry=registration['entry'],request=registration['request'],
                geometry_guard=registration['geometry_guard'],totals=totals,traversals=rows)


def with_observations(book,registration,archive):
    read=spline.delegate_reader.base.call_in_scope(spline.with_cache_observations,
                  source=source,output_dir=output_dir,verify_evidence=verify_evidence)
    detail,verified=read(book,registration,archive)
    try:
        result=summarize(book,registration,archive)
        body=(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n').encode()
        if len(body)>=100000:
            raise ValueError('Oversized optional geometry observations')
        output_dir.mkdir(parents=True,exist_ok=True)
        (output_dir/OBSERVATION).write_bytes(body)
        detail['verified_shoulder_geometry']=[OBSERVATION,len(body),sha256(body).hexdigest()]
    except (KeyError,ValueError,TypeError,OSError) as exc:
        detail['verified_shoulder_geometry_observation_error']=dict(type=type(exc).__name__,message=str(exc))
    return detail,verified


def run(a):
    q=source.signed([str(a.plan),a.plan_sha256])
    source.check(q['previous_geometry_reader']==PREVIOUS and source.digest(Path(legacy.__file__))==PREVIOUS[1]
                 and q['spline_reader']==legacy.PREVIOUS and source.digest(Path(spline.__file__))==legacy.PREVIOUS[1],
                 'Different original H040 field reader')
    read=spline.delegate_reader.base.call_in_scope(spline.read,source=source,HERE=HERE,SCHEMA=SCHEMA,
                                                with_cache_observations=with_observations)
    read(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):
        cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
