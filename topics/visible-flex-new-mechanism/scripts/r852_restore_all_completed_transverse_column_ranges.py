"""Recover the authenticated R852 source and all native rows in one physical ZIP pass."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO,receive,require,space
import r811_r850_stage_immutable_ancestors_and_run_original as shared
from r852_complete_natural229_all_operands_and_costs import (
    SOURCE, REQUEST, PRINTED, CURRENT, NEXT, DOCS, OLD_RUN, IDENT, RUN, check_name, pin, plain, verify, write)


PROVIDER='r852-complete-229-native-provider.json'
ADMIN_DOCS=('all-original-member-index.json','all-native-semantic-operands.json',
            'complete-cost-by-run-and-kind.json','full-failures-and-terminal-stack.json')
GIB=2**30


def load_metadata(description,folder):
    source=description['completed_metadata']
    transport=receive(source,folder/'official-metadata.zip')
    bundle=folder/'official-metadata';bundle.mkdir()
    with ZipFile(folder/'official-metadata.zip') as z:
        entries=z.infolist();names=[check_name(e) for e in entries]
        require(len(names)==len(set(names)),'Duplicate metadata names.')
        name,=[n for n in names if Path(n).name==PROVIDER]
        root=name[:-len(PROVIDER)]
        out=bundle/root
        measured={};all_files={}
        for e in entries:
            if e.is_dir():continue
            dest=bundle/e.filename;dest.parent.mkdir(parents=True,exist_ok=True)
            h=sha256()
            with z.open(e) as rd,dest.open('xb') as wr:
                for data in iter(lambda:rd.read(1<<20),b''):
                    h.update(data);wr.write(data)
            require(dest.stat().st_size==e.file_size,'Short metadata member '+e.filename)
            actual=dict(bytes=e.file_size,sha256=h.hexdigest())
            all_files[e.filename]=actual
            if e.filename.startswith(root):measured[e.filename[len(root):]]=actual
    require(measured[PROVIDER]==description['provider_member'],'Different official member identity.')
    official=json.loads((out/PROVIDER).read_bytes())
    require(official['original']==description['original']==SOURCE and official['original_request']==REQUEST
            and official['printed_terminal']==PRINTED and official['identity']==IDENT
            and official['native_units_per_run']=={OLD_RUN:1670,RUN:76782}
            and official['entire_paid_objects']==78452 and official['new_completed_leaves']==274
            and official['current_vector']==CURRENT and plain(official['exact_next_unpaid'])==plain(NEXT)
            and all(measured[n]==expected for n,expected in official['metadata_members'].items())
            and pin((out/'original-229-request.json').read_bytes())==REQUEST,
            'Wrong source, checkpoint, accounting or official metadata file.')
    write(bundle/'receipt-verified-all-metadata-files.json',all_files)
    write(out/'current-official-metadata-transport.json',transport)
    return bundle,out,official


def restore(args):
    description=json.loads(args.provider.read_bytes())
    output=args.state;anc=args.ancestor_state
    require(not output.exists() and anc.is_dir() and not (anc/'paid').exists(),'Occupied output or invalid donor staging.')
    output.parent.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(prefix='r852-natural229-',dir=output.parent) as dirname:
        work=Path(dirname);bundle,admin,original=load_metadata(description,work)
        original_inventory=json.loads((admin/ADMIN_DOCS[0]).read_bytes())
        growth_budget=(24+3+2)*GIB
        estimated_bytes=sum(a[0] for a in original_inventory.values())
        # The active files are regular writable files. Immutable donor reads
        # use bounded caches. The axial archive has already been staged.
        capacity=space(output.parent,estimated_bytes+growth_budget)
        stage=work/'live';stage.mkdir();audit=work/'current-verification';audit.mkdir()
        tag=original['transport']['whole']['strong_etag']
        current=verify(audit,args.original_request,args.printed,stage,expected_tag=tag)
        require(current['whole']['sha256']==SOURCE['artifact_sha256']
            and current['whole']['bytes']==SOURCE['artifact_bytes']
            and current['whole']['strong_etag']==tag and current['full_cost']==original['full_cost']
            and current['native_root']==original['native_root'] and current['exact_next_unpaid']==NEXT
            and current['native_units_per_run']==original['native_units_per_run']
            and all(current['metadata_members'][n]==original['metadata_members'][n] for n in ADMIN_DOCS),
            'Different scientific content after rereading the complete original.')
        events=json.loads((admin/'full-failures-and-terminal-stack.json').read_bytes())
        require(not events['terminal_deferred_outer_to_inner'] and not any(events['open_at_eof'].values())
                and all(row['run']==OLD_RUN for row in events['failed_or_deferred']),
                'An unpaid outer transaction precedes the reported material column.')
        native=audit/'native-tree'
        for rel,x in original_inventory.items():
            if rel.startswith('paid/'):continue
            require((native/rel).is_file() and (admin/'native-tree'/rel).is_file()
                    and original['native_root'].get(rel,x)==x,'Missing scientific document '+rel)
            # The official metadata producer retained each original non-paid file.
            with (admin/'native-tree'/rel).open('rb') as fd:
                require(sha256_file(fd)==x[1] and (admin/'native-tree'/rel).stat().st_size==x[0],
                        'Different official copy of '+rel)
        for path in native.iterdir():path.rename(stage/path.name)
        hist=stage/'previous-natural'/RUN;hist.mkdir(parents=True,exist_ok=False)
        for n in DOCS:shutil.copyfile(stage/n,hist/n)
        require((stage/'terminal.json').read_bytes()==args.printed.read_bytes()+b'\n','Different native terminal.')
        source=json.loads((stage/'input-identity.json').read_bytes())
        dirs=shared.inputs('r850')|{'axial':Path('r850-original-paid-axial')}
        actual={n:sha256((d/'completed-provider-receipt.json').read_bytes()).hexdigest() for n,d in dirs.items()}
        require(source['settings']['receipts']==actual,'Different one of the five original scientific providers.')
        paid=json.loads((admin/ADMIN_DOCS[1]).read_bytes())
        require(len(paid)==78452 and set(paid)=={'paid/'+d.name for d in (stage/'paid').iterdir()}
                and not (stage/'paid'/(NEXT['kind']+'-'+sha256(plain([IDENT,NEXT['kind'],NEXT['key']]).encode()).hexdigest()+'.npz')).exists(),
                'Incomplete native scientific namespace or previously paid frontier.')
        write(hist/'completed-original-paid-names.json',sorted(paid))
        write(hist/'verified-scientific-restart.json',dict(original_input=IDENT,original=SOURCE,
            metadata=description['completed_metadata'],provider_member=description['provider_member'],
            current=CURRENT,next=NEXT,native_root=current['native_root'],full_cost=current['full_cost'],
            actual_five_parent_receipts=actual,confirmed_native_units=len(paid),old_costs=current['native_units_per_run'],
            reserved_growth_and_transport_bytes=growth_budget,space=capacity,new_science_units=0))
        # A single copy of the paid tree is archived. The completed metadata is
        # preserved with all its original documents, inventory, fees and receipt.
        shutil.move(str(bundle),str(hist/'official-original-metadata'))
        shutil.move(str(anc),str(hist/'new-ancestor-administration'))
        shutil.move(str(audit/'complete-original-transport.json'),str(hist/'current-full-original-transfer.json'))
        stage.rename(output)
    print('R852_ACTUAL_ALL_NATIVE_COLUMNS_RESTORED',plain(dict(paid=len(paid),next=NEXT)),flush=True)


def sha256_file(source):
    digest=sha256()
    for block in iter(lambda:source.read(1<<20),b''):digest.update(block)
    return digest.hexdigest()


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'Use the original hosted scientific allocation.')
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['restore','serve'])
    p.add_argument('--provider',type=Path);p.add_argument('--state',type=Path,default=Path('r852-paid-state'))
    p.add_argument('--original-request',type=Path);p.add_argument('--printed',type=Path)
    p.add_argument('--ancestor-state',type=Path);p.add_argument('--scientific-request',type=Path)
    a=p.parse_args()
    if a.mode=='restore':restore(a)
    else:
        require(a.scientific_request and (a.state/'previous-natural'/RUN/'verified-scientific-restart.json').is_file(),
                'The completed physical operands must be restored before continuing.')
        a.case='r850';a.source_run=SOURCE['run_id'];a.lane='R852-complete-transverse-phase'
        shared.CURRENT['r850']=str(a.state)
        shared.serve(a)


if __name__=='__main__':main()
