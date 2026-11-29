"""Administrative recovery of the natural R862 endpoint for independent signed diagnostics."""
import argparse
from pathlib import Path, PurePosixPath
import json
import os
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_complete_first_closed_shell_native_metadata import sha, plain
from r862_receive_all_3884_native_and_three_differentials import SOURCE, safe, pin


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--provider',required=True,type=Path);parser.add_argument('--out',required=True,type=Path)
    a=parser.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public allocation required')
    spec=json.loads(a.provider.read_bytes())
    require(spec['original']==SOURCE and not a.out.exists(),'ambiguous administrative source or destination')
    dst=a.out.with_name(a.out.name+'.receiving');require(not dst.exists(),'unfinished donor already exists');dst.mkdir(parents=True)
    meta=dst/'metadata.zip'
    space(dst,3*SOURCE['artifact_bytes']+2**30)
    transport=receive(spec['metadata_allocation'],meta)
    with ZipFile(meta) as z:
        names=[safe(x) for x in z.infolist() if not x.is_dir()]
        require(len(names)==len(set(names)), 'duplicate authenticated metadata archive members')
        filename='complete-r862-original-provider.json'
        hits=[n for n in names if PurePosixPath(n).name==filename]
        require(len(hits)==1,'ambiguous native provider member')
        raw=z.read(hits[0]);rep=json.loads(raw);prefix=hits[0][:-len(filename)]
        require(pin(raw)==spec['provider_member'] and rep['source']==SOURCE and rep['paid_total']==3884
                and rep['accepted']==0 and rep['trial_count']==0 and rep['terminal'] and rep['next'] is None,
                'different original native provider')
        (dst/filename).write_bytes(raw)
        expected={'original.zip':dict(bytes=SOURCE['artifact_bytes'],sha256=SOURCE['artifact_sha256']),
             'all-original-models-and-signed-material-units.json':rep['model_index'],
             'all-original-member-inventory.json':rep['inventory'],
             'final.json':rep['native_final'],'cost.jsonl':rep['cost']}
        import hashlib
        for n,pr in expected.items():
            h=hashlib.sha256();size=0
            with z.open(prefix+n) as inp,(dst/n).open('xb') as f:
                for piece in iter(lambda:inp.read(2**20),b''):
                    h.update(piece);size+=len(piece);f.write(piece)
            require(size==pr['bytes'] and h.hexdigest()==pr['sha256'],'different original '+n)
    meta.unlink()
    receipt=dict(original=SOURCE,metadata_allocation=spec['metadata_allocation'],provider_member=pin(raw),
                 transport=transport,verified_originals=expected,source_scientific_units=3884,
                 new_scientific_units=0)
    (dst/'authenticated-native-receipt.json').write_text(plain(receipt)+'\n')
    dst.rename(a.out)
    print('R862_DIAGNOSTIC_DONOR',plain(receipt),flush=True)


if __name__=='__main__':main()
