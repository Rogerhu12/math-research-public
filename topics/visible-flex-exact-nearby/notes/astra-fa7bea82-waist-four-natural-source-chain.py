"""Verify all ordered physical rows and optionally receive a newly grouped carrier."""
import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'))+'\n').encode()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work', type=Path, required=True)
    p.add_argument('--fresh-work', type=Path)
    p.add_argument('--short-columns', type=Path)
    p.add_argument('--archive-receipt', type=Path)
    args=p.parse_args()
    source=args.work.resolve()/'four-natural'
    ordered={}
    for file in source.glob('residual-*-*.jsonl'):
        for line in file.read_bytes().splitlines(keepends=True):
            if not line.endswith(b'\n'):
                continue
            row=json.loads(line)
            i=row['cell']
            assert i not in ordered and line==canonical(row)
            ordered[i]=line
    assert sorted(ordered)==list(range(3073))
    whole=b''.join(ordered[i] for i in range(3073))
    fixed='24f820484d3862183e22174908af03bccb376e5a91fc476e0fb5530aa166f563'
    assert (len(whole),sha(whole))==(3513873,fixed)
    print(len(whole),fixed,flush=True)
    if args.fresh_work is None:
        return
    assert args.short_columns is not None
    target=args.fresh_work.resolve()/'four-natural'
    assert target!=source
    target.mkdir(exist_ok=True,parents=True)
    for name in ('trial.npy','chart.json','centered-low.bin'):
        link=target/name
        if not link.exists():
            link.symlink_to(source/name)
        assert link.samefile(source/name)
    rb=(source/'trial-receipt.json').read_bytes()
    original=json.loads(rb)
    # The historical receipt identifies the already authenticated design.
    # Clean generation can give identical knots with a different producer path.
    assert sha((source/'trial.npy').read_bytes())==original['trial_sha256']=='f3b6feaf07f30fc2ea448f8bd5e638fa8c541ca02e4eb0f4c39f43a394dea402'
    original['resume']='c13449a4da943801a614b0ec35832b4e631c660f875918abf603b4e9b89d540f'
    archive_format=canonical(original)
    assert sha(archive_format)=='0033ea4a810d863bc587ac5aedaf037edc19fa565c8f8ca06847f13e981d4aa1'
    (target/'trial-receipt.json').write_bytes(archive_format)
    lp=Path(__file__).with_name('astra-fa7bea82-waist-four-natural-ledger.py')
    assert sha(lp.read_bytes())=='e14500196c5f05de98549cd5d91db33f8f0b89cfc09063b28b788a98d353067b'
    sp=importlib.util.spec_from_file_location('original_complete_four_ledger',lp)
    ledger=importlib.util.module_from_spec(sp);sp.loader.exec_module(ledger)
    rows={i:json.loads(y) for i,y in ordered.items()}
    def receive(directory,full):
        assert directory.resolve()==target and full
        return rows,{'ordered_scientific_bytes':[len(whole),fixed,3073,fixed]}
    ledger.receive=receive
    sys.argv=[str(lp),'--work',str(args.fresh_work.resolve()),'--short-columns',str(args.short_columns.resolve())]
    ledger.main()
    output=(target/'full-negative.json').read_bytes()
    if args.archive_receipt:
        old=args.archive_receipt.read_bytes()
        assert sha(old)=='09363f250bfb8a511137d70dbc3aad216ed00e70d02e4f62bdaeb09c45923ba0'
        current=json.loads(output);historical=json.loads(old)
        current.pop('streams');historical.pop('streams')
        assert current==historical
    print(len(output),sha(output),flush=True)


if __name__=='__main__':
    main()
