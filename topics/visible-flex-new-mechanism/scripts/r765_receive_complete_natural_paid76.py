"""Authenticate the complete R765 paid-76 ZIP and all its native scientific operands in one ordered pass."""
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import numpy as np
from completed_artifact_prefetch_20261128 import REPO, verified_metadata
from r765_receive_complete_natural_paid64 import cost_rows, q_id, ROOTS
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r827_r829_complete_natural_records import binding, check, copy_member, digest, inventory, plain

SPEC=dict(label='r765-paid76',run_id=46254744174,job_id=141328018047,
          head_sha='2b6ea86e81c8a95171dbfd94194b3c349e57cedf',naturally_completed_at='2026-11-29T13:07:42Z',
          expected_conclusion='success',artifact_id=15312176128,artifact_bytes=102050883558,
          artifact_sha256='4d3ef80c13225dd0a895af7bedfd3b0065574160f765bf9ad6a2a400b231c687')
COMP=Path('topics/visible-flex-new-mechanism/computations')
REQUEST=COMP/'request-r765-paid64-durable-ranges-resume-20261129.json'
ID='9b2ffd51964a7d518767407659168150a9d7fb9d43b72cfe292bb41564e6a605'
FIRST='2552523a80a81de99ae27fe4653d440978991dfb032c976775b7e8b300b820ba'
SAVED_Q='da35f964d615034cd4105f87231bd6ca419d380d0e400bf2603dbb6a55a6760c'
PROBE_Q='f2e8f14d6373739b31affc43d06392a3615832c6ce9787fd0cb8b5a93634df60'
NEXT=dict(run='46254744174-1',kind='r765_original_probe_channels',
          key=[1.0,5,1,dict(dtype='<f8',shape=[1752],sha256=PROBE_Q)])
PREFIX64=dict(bytes=27428528,sha256='b92745ebaab6c4c433793e30598e2c9e7840cf791341fefb1100d6b48811d6fa',rows=69274)
NESTED=dict(bytes=131986191,sha256='b7e6f6157dcbe1f8e4c62b62a02d89e6cc26f51c715247fbc8d3b4271824822a')


def write(path,value):
    raw=(plain(value)+'\n').encode()
    path.write_bytes(raw)
    return binding(raw)


def header(src,identity,name):
    with ZipFile(src) as a:
        entries=inventory(a.infolist())
        check(all(e['name'].endswith('.npy') for e in entries) and a.testzip() is None,'damaged native operand '+name)
        with a.open('meta.npy') as f:meta=np.lib.format.read_array(f,allow_pickle=False)
        check(meta.ndim==1 and meta.dtype==np.dtype('uint8'),'non-native header '+name)
        raw=meta.tobytes()
        data=json.loads(raw);sem=data['semantic']
        check(len(sem)==3 and sem[0]==identity and 'tree' in data,'different native header '+name)
        k=digest(plain(sem).encode())
        check(name=='paid/'+sem[1]+'-'+k+'.npz','different semantic filename '+name)
        return dict(kind=sem[1],semantic_sha256=k,header_sha256=digest(raw),arrays=len(entries))


def validate(out,files,headers,first):
    roots={n:(out/'native'/n).read_bytes() for n in ROOTS}
    terminal=roots['terminal.json']
    check(len(terminal)==109477 and terminal.endswith(b'\n') and
          digest(terminal[:-1])=='b8d12546e136a54cdcd946ea9ad3657971ee9b9945735221e8cb638df3525670','different printed terminal')
    end,state,inp,source=[json.loads(roots[n]) for n in ROOTS[:4]]
    check(digest(plain(inp).encode())==end['input_identity']==ID and source==end['seed_identity']
          and end['run']==NEXT['run'] and end['error'] is None and plain(end['active_operation'])==plain(NEXT),
          'different scientific identity, phase or physical probe')
    check([state[k] for k in ('accepted','phase_index','degree','iteration','line')]==[76,9,5,8,0] and
          state['current']==end['retained_paired_field'] and len(state['records'])==end['finished_phase_records']==9 and
          end['accepted']==76 and end['next_iteration']==8 and end['next_backtrack']==0 and end['phase_index']==9 and
          state['q']==end['warm_q_for_next_operation'] and state['current_q']==end['retained_q_values'] and
          q_id(state['q'])==q_id(state['current_q'])==state['current']['q']['sha256']==SAVED_Q,
          'different actual complete paired control or continuation')
    check(end['terminal_physical']['q']==state['current']['q'] and not end['certified_all_phase_or_global_reach']
          and end['terminal_physical']['status']=='deferred after the two complete augmented fields',
          'different physical qualification')
    cost=roots['cost.jsonl'];prefix=cost[:PREFIX64['bytes']]
    check(prefix.endswith(b'\n') and prefix.count(b'\n')==PREFIX64['rows'] and binding(prefix)==
          {k:PREFIX64[k] for k in ('bytes','sha256')},'different paid-64 fee prefix')
    groups=cost_rows(cost)
    paid=set();old=set();counts=Counter();local=Counter();local_events=Counter();seen_front=[]
    for lineno,line in enumerate(cost.splitlines(),1):
        row=json.loads(line);kind,key,ev=row['kind'],row['key'],row['event']
        if row['run']==end['run']:
            local_events[ev]+=1;local[ev,kind]+=1
            if plain([kind,key])==plain([NEXT['kind'],NEXT['key']]):seen_front.append([lineno,row])
        if ev!='saved':continue
        old_id=row['run']=='46190302168-1';h=FIRST if old_id else ID
        name='paid/'+kind+'-'+digest(plain([h,kind,key]).encode())+'.npz'
        got=old if old_id else paid
        length=first[name]['bytes'] if old_id else files[name]['bytes']
        check(name=='paid/'+row['file'] and name not in got and length==row['bytes'],'different original expense '+name)
        got.add(name);counts[kind]+=1
    check(set(first)==old and len(old)==465 and paid==set(headers),'different complete original native dictionary')
    check(dict(counts)=={k:v['saved'] for k,v in end['all_archived_cost'].items() if 'started' in v},
          'different cumulative complete operators')
    for ev,prefix in [('saved','finished_'),('start','started_')]:
        check({k:n for (e,k),n in local.items() if e==ev}==
              {k[len(prefix):]:n for k,n in end['this_allocation_counts'].items() if k.startswith(prefix)},
              'different original local '+ev+' totals')
    unpaid='paid/'+NEXT['kind']+'-'+digest(plain([ID,NEXT['kind'],NEXT['key']]).encode())+'.npz'
    check(not seen_front and unpaid not in paid and len(paid)+len(old)==39455 and local_events=={'saved':4819,'start':4819}
          and groups['events']=={'saved':39455,'start':39456,'failed':1},'different actual expense or pending probe')
    groups['paid64_prefix']=PREFIX64;groups['new_rows_after_prefix']=groups['rows']-PREFIX64['rows']
    return end,state,groups,dict(current=state['current']['q'],specifically_unpaid=NEXT,unpaid_filename=unpaid,
        previous_total_saved=34636,new_saved=4819,original_counted=39455,old_nested_paid=465,
        local_events=dict(local_events),matching_unpaid_journal_rows=seen_front)


def main():
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'public original transport required')
    request=REQUEST.read_bytes();req=json.loads(request)
    check(len(req['source_sha256'])==101 and binding(request)==dict(bytes=22927,
          sha256='1ba42b159d8954ccd28da84430e3cecaea934245fc0444d0984401036a46186a'),'different actual 101 request')
    official=verified_metadata(SPEC);work=Path(os.environ['RUNNER_TEMP']);out=work/'r765-paid76-metadata';out.mkdir()
    files={};headers={};first={};spec=dict(SPEC)
    with TemporaryDirectory(dir=work) as td,OrderedOriginal(spec) as rd,ZipFile(rd) as a:
        entries=a.infolist();idx=inventory(entries)
        spec['strong_etag']=rd.directory.etag;rd.ordered();temp=Path(td)/'one-member'
        for e in sorted(entries,key=lambda x:x.header_offset):
            if e.is_dir():continue
            n=e.filename;doc=n.endswith(('.json','.jsonl'))
            dest=out/'native'/n if doc else temp
            files[n]=copy_member(a,e,dest)
            if n.startswith('paid/'):headers[n]=header(dest,ID,n)
            if n=='r765-first-original.zip':
                check(files[n]==NESTED,'different initial immutable archive')
                with ZipFile(dest) as inner:
                    for info in inner.infolist():
                        if not info.filename.startswith('paid/') or info.is_dir():continue
                        payload=inner.read(info);name=info.filename
                        check(name not in first,'duplicate original nested paid name')
                        first[name]=dict(**binding(payload),**header(io.BytesIO(payload),FIRST,name))
            if not doc:temp.unlink()
        whole=rd.verify()
    end,state,groups,fees=validate(out,files,headers,first)
    appendices={n:write(out/n,v) for n,v in [('original-member-index.json',idx),('all-file-sha256.json',files),
                ('native-root-headers.json',headers),('first465-headers.json',first),('complete-original-cost-groups.json',groups)]}
    report=dict(source=SPEC,official_source=official,whole_source=whole,original_request=binding(request),
        whole_zip_sha256_recomputed=True,archive_members=len(idx),uncompressed_bytes=sum(r['bytes'] for r in idx),
        native_roots={n:files[n] for n in ROOTS},appendices=appendices,fees=fees,
        previous_prefixes={k:v for k,v in groups.items() if k.endswith('_prefix')},
        accepted=76,phase_index=9,finished_phase_records=9,iteration=8,retained=state['current']['q'],exact_next=NEXT,
        full_R765_J=end['all_archived_cost']['r765_complete_augmented_operator']['saved'],
        full_R765_spectra=end['all_archived_cost']['tsqr_svd']['saved'],
        original_R760=end['all_archived_cost']['original_R760_operators'],original_events=groups['events'],
        transient_whole_zip_bytes=0,scientific_evaluations=0,old_log_reads=0)
    pin=write(out/'complete-r765-paid76-native-provider.json',report)
    print('R765_PAID76_COMPLETE_NATIVE',plain(dict(report,provider_member=pin)),flush=True)


if __name__=='__main__':main()
