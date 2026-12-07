"""Read the original held-field archives once and publish their measured current fields and active searches."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import json

import read_five_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d as physical
import receive_four_held_field_measurements_and_active_material_searches_from_the_completed_reader_4f20805d as small


class Documents:
    def __init__(self, folder):
        self.folder = folder

    def read(self, name):
        small.check(name == Path(name).name, 'Unexpected generated table path')
        return (self.folder / name).read_bytes()


def registration(c, old):
    arc = c['archive']
    execution = [arc['run_id'], arc['job_id'], arc['source_commit']]
    if c['expected_execution'] is not None:
        small.check(c['expected_execution'] == execution, 'Different bound physical job')
    receipt = c['resumed_measurement']
    if receipt is None:
        small.check(c['request'] == old['request'] and c['job'] == old['job'], 'Different original return-310 job')
        baseline = None
    else:
        baseline = small.signed(receipt)
        small.check(baseline['case'] == c['key'] and baseline['archive_read_complete'] and baseline['archive'] == old['archive'],
                    'Different received restart field or source archive')
        job = small.signed(c['job'])
        if c['key'] == physical.SHORT:
            small.check(c['request'] == old['request'] and job['args'][-4:] == [
                '--later','{task}/'+receipt[0],'--later-sha256',receipt[1]], 'Different saved short-step restart')
        else:
            request = small.signed(c['request'])
            small.check(request.pop('restart_archive') == old['archive'] and request == small.signed(old['request']),
                        'Different positive-material restart')
    row = dict(key=c['key'], job_id=arc['job_id'], archive=arc,
               worker=old['worker'], job=c['job'], request=c['request'])
    return row, baseline


def compare_restart(out, baseline):
    if baseline is None:
        return
    if out['case'] == physical.SHORT:
        earlier=baseline['accepted_updates']
        current=out.get('accepted_updates', [])
        saved=out.get('current_field') or {}
        has_chain=bool(saved.get('pointer') and saved.get('state') and 'accepted_updates' in out)
    else:
        earlier=baseline['accepted_field']['history']
        saved=out.get('accepted_field') or {}
        current=saved.get('history', [])
        has_chain=bool(saved.get('state') and 'history' in saved)
    restored=out.get('restart_receipt') is not None
    lineage=current[:len(earlier)] == earlier if restored and has_chain else None
    state=('current field and accepted history available' if restored and has_chain else
           'current field or accepted history unavailable' if restored else 'no restart marker')
    out['continuation_of_received_field'] = dict(prior_updates=len(earlier), current_updates=len(current) if has_chain else None,
        state=state,previous_x_d=baseline['current_x_d'],received_history_prefix_matches=lineage,
        additional_accepted_updates=len(current)-len(earlier) if lineage else None)
    if lineage is False:
        out['archive_read_complete']=False
        out.setdefault('read_error',dict(reason='Accepted history differs from the registered restart field'))


def one(folder, c, old, base):
    row,baseline=registration(c,old)
    arc=row['archive']
    plan=dict(run_id=arc['run_id'],source_commit=arc['source_commit'],
              reader=base['reader'],reader_plan=base['reader_plan'],cases=[row])
    request=folder/'physical_read.json'
    raw=small.encoded(plan);request.write_bytes(raw)
    docs=folder/'documents'
    args=SimpleNamespace(plan=request,plan_sha256=physical.prior.digest(raw),out=docs,grid_dir=folder/'grid')
    name='actual_'+c['key']+'_after_the_measured_searches.json'
    try:
        physical.run(args)
    except Exception:
        if not (docs/name).is_file():
            raise
        if json.loads((docs/name).read_bytes()).get('archive_read_complete') is not False:
            raise
    source=Documents(docs)
    data=source.read(name);doc=json.loads(data)
    small.check(doc['case']==row['key'] and doc['archive']==arc and doc['worker']==row['worker']
                and doc['input_parameters']==row['request'] and doc['new_integrations']==doc['new_equilibria']==0,
                'Different physical archive measurement')
    refs=[small.identity(name,data)]
    small.expand(source,row['key'],doc,refs)
    out=small.compact(doc,refs)
    compare_restart(out,baseline)
    out['restart_measurement']=c['resumed_measurement']
    return out,refs


def run(a):
    p=small.signed([str(a.plan),a.plan_sha256])
    small.signed(p['physical_reader'],False)
    small.signed(p['compact_reader'],False)
    small.check((small.BASE/p['physical_reader'][0]).resolve()==Path(physical.__file__).resolve()
                and (small.BASE/p['compact_reader'][0]).resolve()==Path(small.__file__).resolve(),
                'Different archive or scientific-table reader')
    base=small.signed(p['previous_requests'])
    old={r['key']:r for r in base['cases']}
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    idx=dict(physical_reader=p['physical_reader'],compact_reader=p['compact_reader'],reader_plan_sha256=a.plan_sha256,
             document_scope='Generated full measurement documents and category tables. Regenerate them from each listed physical ZIP with the registered physical reader.',
             cases={},unbound=[],new_integrations=0,new_equilibria=0)
    files={};errors=[]
    for case in p['cases']:
        key=case['key'];arc=case['archive']
        if arc is None:
            idx['unbound'].append(key)
            continue
        try:
            with TemporaryDirectory(dir=a.grid_dir) as td:
                out,refs=one(Path(td),case,old[key],base)
        except Exception as exc:
            refs=[]
            out=dict(case=key,archive=arc,archive_read_complete=False,read_error=dict(type=type(exc).__name__,reason=str(exc)))
        if not out['archive_read_complete']:
            errors.append(key)
        filename='current_'+key+'_material_state_and_search.json'
        payload=small.encoded(out)
        files[key]=filename,payload
        idx['cases'][key]=dict(physical_archive=arc,worker=old[key]['worker'],request=case['request'],job=case['job'],
            restart_measurement=case['resumed_measurement'],generated_documents=refs,
            current_x_d=out.get('current_x_d'),stage=out.get('reported_stage') or out.get('stage'),
            archive_read_complete=out['archive_read_complete'],compact_bytes=len(payload),
            published=small.identity(filename,payload))
        if 'read_error' in out:
            idx['cases'][key]['read_error']=out['read_error']
    idx['publication']='current fields and active searches'
    if len(small.encoded(idx))+sum(len(d) for _,d in files.values()) <= small.BUDGET:
        for fn, data in files.values():
            (a.out/fn).write_bytes(data)
    else:
        idx['publication']='physical sources, generated member signatures and measured compact sizes'
        for r in idx['cases'].values():
            del r['published']
    data=small.encoded(idx)
    small.check(len(data)<=small.BUDGET,'Oversize physical-archive catalog')
    (a.out/'held_material_archive_sources_and_measured_document_index.json').write_bytes(data)
    if errors:
        raise ValueError('Incomplete archive read in '+', '.join(errors))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir'):
        cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
