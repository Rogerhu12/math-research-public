"""Receive both verified physical checkpoints and the complete natural R877 revised material."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import REPO,receive,require
from r861_r864_complete_native_geometry_checkpoint import paths,sha,plain,pin,write
from r861_r864_restore_all_geometry_native_and_fees import restore


def material(spec,out):
    require(not out.exists(),'Existing R877 material output')
    tmp=out.with_name(out.name+'.receiving')
    require(not tmp.exists(),'Existing partial R877 output')
    tmp.mkdir(parents=True)
    data=tmp/'original.zip'
    transfer=receive(spec['R877'],data)
    with ZipFile(data) as z:
        rows=paths(z);names={v['name'] for v in rows}
        candidates=[n[:-len('new-fixed-material.json')] for n in names if Path(n).name=='new-fixed-material.json']
        require(len(candidates)==1,'Ambiguous R877 material')
        base=candidates[0];digests={}
        for info in sorted(z.infolist(),key=lambda i:i.header_offset):
            if info.is_dir():continue
            h=hashlib.sha256();size=0
            with z.open(info) as stream:
                for b in iter(lambda:stream.read(2**20),b''):h.update(b);size+=len(b)
            require(size==info.file_size,'Incomplete R877 original')
            digests[info.filename]=dict(bytes=size,sha256=h.hexdigest())
        final=z.read(base+'final.json')
        require(final.endswith(b'\n') and pin(final[:-1])==spec['R877_original_terminal_without_lf'],
                'Different original real R877 terminal')
        state=json.loads(final);design=json.loads(z.read(base+'new-fixed-material.json'))
        require(state['identity']==spec['R877_identity'] and state['parent_identity']==spec['R874_identity'] and
                state['new_units']==spec['R877_original_units'] and
                state['new_exclusive_nanoseconds']==spec['R877_exclusive_nanoseconds'] and
                state['original_complete_receipt']['all_units']==spec['R874_original_units'] and
                state['next_unstarted'] is None and design==state['new_distinct_fixed_material'],
                'Different genuine R877 or R874 scientific state')
        saved={};total=0
        with z.open(base+'events.jsonl') as f:
            for line in f:
                v=json.loads(line);total+=v['exclusive_nanoseconds']
                if v['status']=='saved':
                    uid=v['unit'];require(uid not in saved,'Duplicate saved R877 operand');saved[uid]=v
        require(total==state['new_exclusive_nanoseconds'] and len(saved)==state['new_units'],
                'Missing original R877 fee')
        files={base+'units/'+k+'.json' for k in saved}
        require(files=={n for n in names if n.startswith(base+'units/') and not n.endswith('/')},
                'Missing original scientific operand')
        cells=[];right={}
        for uid,event in saved.items():
            obj=json.loads(z.read(base+'units/'+uid+'.json'));kind,key=obj['kind'],obj['key']
            require(sha(plain([state['identity'],kind,key]).encode())==uid and obj['identity']==state['identity'] and
                    obj['exclusive_nanoseconds']==event['exclusive_nanoseconds'] and obj['kind']==event['kind'] and
                    sha(plain(obj['value']).encode())==obj['value_sha256'],'Different retained R877 operand')
            if kind=='independent_long_material_cell':cells.append([*key,obj['value']])
            if kind=='fixed_right_turn_signed_radius_increment':
                cut,j,n=key
                require(cut==design['original_outer_cut_unit'] and n==256 and j not in right,'Different signed turn quadrature')
                right[j]=obj['value']
        require(set(right)==set(range(256)) and cells,'Missing fixed turn or initial primitive')
        write(tmp/'selected-original-material-primitives.json',dict(design=design,first=cells,right=[right[i] for i in range(256)]))
        write(tmp/'full-original-file-hashes.json',digests)
        write(tmp/'complete-transfer.json',dict(source=spec['R877'],administrative_transport=transfer,
              native=pin(final),all_members=len(rows),all_files=len(digests),all_saved=len(saved),
              all_exclusive_nanoseconds=total,old_scientific_replays=0,old_logs_requested=0))
    tmp.rename(out)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'Public completed-byte receiver only.')
    p=argparse.ArgumentParser();p.add_argument('--provider',type=Path,required=True)
    args=p.parse_args();s=json.loads(args.provider.read_bytes())
    for c in ('861','864'):
        restore(c,s['R'+c],Path('r879-completed-r'+c),None)
    material(s,Path('r879-completed-r877'))


if __name__=='__main__':main()
