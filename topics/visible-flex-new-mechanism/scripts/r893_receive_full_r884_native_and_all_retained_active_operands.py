"""Receive the entire completed R884 archive and the R879 material operands already inside it."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from zipfile import ZipFile
import numpy as np
from completed_artifact_prefetch_20261128 import REPO,receive,require,space
from r851_native_paid_book import aid,plain,sha,save_json
from r861_r864_complete_native_geometry_checkpoint import npz_header,paths,pin
from r861_r864_restore_all_geometry_native_and_fees import restore as geometry_restore
from r893_exact_active_operands_on_the_new_closed_shell import ACTIVE


def extract(archive,stage):
    inventory={}
    with ZipFile(archive) as z:
        directory=paths(z)
        space(stage,sum(row['bytes'] for row in directory)+2**30)
        for item in z.infolist():
            if item.is_dir():continue
            f=stage/item.filename;f.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256()
            with z.open(item) as inp,f.open('xb') as writer:
                for data in iter(lambda:inp.read(2**20),b''):writer.write(data);h.update(data)
            require(f.stat().st_size==item.file_size,'short original '+item.filename)
            inventory[item.filename]=dict(bytes=item.file_size,sha256=h.hexdigest())
    return inventory,directory


def main(args):
    spec=json.loads(args.provider.read_bytes());src=spec['original']
    study=json.loads(args.request.read_bytes())
    require((src['run_id'],src['head_sha'])==(46277912280,'d138ae9c754e49e5280faab4e47762804c905650') and
            pin(args.request.read_bytes())==dict(bytes=44840,sha256='fcf4f8f96fd103ae0affc197febc989b888c9ab22835b65ef3991742fe7625a2') and
            len(study['source_sha256'])==128,'wrong original R884 scientific allocation')
    proof=args.out/'previous-natural'/str(src['run_id'])
    proof.mkdir(parents=True,exist_ok=False)
    archive=proof/'complete-original.zip'
    transport=receive(src,archive)
    save_json(proof/'whole-transfer.json',transport)
    stage=Path('r893-parent-r884.receiving');stage.mkdir()
    files,directory=extract(archive,stage)
    save_json(proof/'original-directory.json',directory)
    save_json(proof/'original-member-sha256.json',files)
    account=json.loads((stage/'input-identity.json').read_bytes())
    fp=sha(plain(account).encode())
    require(account['source']==study['scope']['scientific_bindings'] and fp==spec['identity'],
            'different original scientific source')
    statefile=stage/'checkpoint.json'
    state=json.loads(statefile.read_bytes()) if statefile.is_file() else None
    if state is not None:
        require(state['identity']==fp,'different original scientific state')
        if state.get('q') is not None:
            require(aid(np.array(state['q'],dtype='<f8'))==state['q_id'] and len(state['q'])==346,
                    'different actual retained shape')
    endfile=stage/'final.json';raw=endfile.read_bytes()
    require(pin(raw)==spec['native_final'] and raw.rstrip(b'\n')==args.endpoint.read_bytes().rstrip(b'\n')
            and pin(args.endpoint.read_bytes())==spec['printed'],'different original whole endpoint')
    final=json.loads(raw)
    require(final['identity']==fp and (stage/'partial-readout.json').read_bytes()==raw,
            'different original final/partial material report')
    saved={};failed=[];pending=[];events=Counter();sci=0.;run=str(src['run_id'])+'-1'
    ledger=stage/'cost.jsonl'
    with ledger.open('rb') as f:
        for line in f:
            row=json.loads(line);kind,key,event=row['kind'],row['key'],row['event']
            name=kind+'-'+sha(plain([fp,kind,key]).encode())+'.npz'
            require(name==row['file'] and row['run']==run,'different native ledger identity')
            events[event]+=1
            if event=='start':pending.append(name);continue
            require(pending and pending.pop()==name and event in ('saved','failed'),'different original fee nesting')
            sci+=row['seconds']
            if event=='failed':failed.append(row);continue
            info=files['units/'+name];require(info['bytes']==row['bytes'] and name not in saved,'different saved file')
            hdr=npz_header((stage/'units'/name).read_bytes())
            require((hdr['id'],hdr['kind'],plain(hdr['key']),hdr['run'],hdr['seconds'])==(fp,kind,plain(key),run,row['seconds']),
                    'changed native payload semantics')
            saved[name]=dict(**info,kind=kind)
    units={k[len('units/'):] for k in files if k.startswith('units/') and k.endswith('.npz')}
    require(units==set(saved) and len(saved)==spec['saved'] and
            events['start']==len(saved)+len(failed) and set(events)<={'start','saved','failed'} and
            not pending and sci==spec['exclusive_seconds'],'different complete cost ledger')
    if 'new_units' in final:require(final['new_units']==len(saved) and final['new_exclusive_seconds']==sci,
                                     'different reported scientific expenses')
    frontier=final['exact_next']
    require(final['clock_limit'] is True and final['complete_continuous_shell'] is False and
            frontier[0]=='R884_entire_fixed_chart_read_on_complete_other_or_original_grid' and
            frontier[0]+'-'+sha(plain([fp,*frontier]).encode())+'.npz' not in saved,
            'Different clock boundary or the reported next whole chart is already saved.')
    oldp='previous-natural/46267077881/'
    olddir=stage/oldp
    given=json.loads((olddir/'verified-native-file-hashes.json').read_bytes())
    old=json.loads((olddir/'verified-original-R879-inventory.json').read_bytes())
    require(old['identity']==account['original879'] and old['saved']==114329 and
            old['official_whole']==account['native879'] and all(files.get(oldp+k)==v for k,v in given.items()),
            'different R879 ancestor or immutable native hash')
    ancestor_provider=json.loads(Path(study['scope']['original_positive_clock_parent']).read_bytes())
    require(old['official_whole']==ancestor_provider['original'],'different R879 original archive')
    ancestor_data=json.loads(Path(ancestor_provider['ancestor_provider']).read_bytes())
    ac=olddir/'completed-parent-account';r877=ac/'R877'
    require(files[oldp+'completed-parent-account/R877/original.zip']['sha256']==ancestor_data['R877']['artifact_sha256'] and
            json.loads((r877/'complete-transfer.json').read_bytes())['all_saved']==1826,
            'different original R877 fixed material')
    cert=dict(official_whole=src,identity=fp,saved=len(saved),events=dict(events),exclusive_seconds=sci,
          failed=failed,retained_state=state,exact_next=final.get('exact_next'),final=pin(raw),
          original_request=pin(args.request.read_bytes()),ancestral_879_signature=old['identity'],
          verified_active_sources={k:v for k,v in saved.items() if v['kind'] in ACTIVE},
          ineligible_historical_units=len([v for v in saved.values() if v['kind'] not in ACTIVE]),
          original_879_native=114329,original_877_native=1826,receipt_science=0)
    save_json(stage/'verified-input-884.json',cert)
    shutil.copyfile(stage/'verified-input-884.json',proof/'verified-input-884.json')
    for name in ('input-identity.json','cost.jsonl','checkpoint.json','partial-readout.json','final.json'):
        if (stage/name).is_file():os.link(stage/name,proof/name)
    stage.rename('r893-parent-r884')
    base=Path('r893-parent-r884')/oldp
    Path('r884-original-r879').symlink_to(base.resolve(),target_is_directory=True)
    (Path('r879-completed-r877')).symlink_to((base/'completed-parent-account/R877').resolve(),target_is_directory=True)
    for code in ('861','864'):
        dst=Path('r879-completed-r'+code)
        geometry_restore(code,ancestor_data['R'+code],dst,None)
        history,=(dst/'previous-natural').iterdir()
        for n in ('cost.jsonl','original-provider.json','checkpoint.json','all-original-file-hashes.json'):
            with (history/n).open('rb') as inp:
                require(hashlib.file_digest(inp,'sha256').hexdigest()==files[oldp+'completed-parent-account/R'+code+'/'+n]['sha256'],
                        'different archived geometry '+code+'/'+n)


if __name__=='__main__':
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'original public source required')
    sys.set_int_max_str_digits(1000000)
    ap=argparse.ArgumentParser()
    for name in ('provider','endpoint','request','out'):ap.add_argument('--'+name,type=Path,required=True)
    main(ap.parse_args())
